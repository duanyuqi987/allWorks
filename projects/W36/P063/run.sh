#!/usr/bin/env bash
set -euo pipefail
if [[ ${1:-} != --inside ]]; then
    exec unshare --user --map-root-user --net bash "$0" --inside "$@"
fi
shift
ip link set lo up
rev=$(git -C "$EW_REPO" rev-parse HEAD)
envdir="$EW_ROOT/envs/P063/$rev"
cache="$EW_ROOT/cache/P063"
python="$envdir/bin/python"
client="$EW_ROOT/projects/W36/P063/replay.py"
llama="$EW_ROOT/envs/P056/b20d25c0039729d5377509de1e1cd3fb6fe7e910/build/bin/llama-server"
export HF_HOME="$cache/hf" TORCH_HOME="$cache/torch" NLTK_DATA="$cache/nltk"
export HF_HUB_OFFLINE=1 HF_HUB_DISABLE_IMPLICIT_TOKEN=1 TRANSFORMERS_OFFLINE=1
export XDG_CACHE_HOME="$cache/xdg-cache" XDG_CONFIG_HOME="$EW_RUN_DIR/config"
export OMP_NUM_THREADS=3 MKL_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
unset OPENAI_API_KEY HF_TOKEN HUGGING_FACE_HUB_TOKEN
if [[ ${1:-} == --upstream ]]; then
    cd "$cache/source-$rev"
    exec "$python" -m pytest -q -ra -p no:cacheprovider \
        tests/test_pcm_blocks.py tests/test_faster_whisper_language_reporting.py \
        tests/test_vad_iterator.py tests/openai_realtime/test_input_resampler.py \
        tests/openai_realtime/test_output_resampling.py tests/openai_realtime/test_realtime_protocol_contract.py \
        tests/openai_realtime/test_websocket_router.py
fi

wait_http() {
    local url=$1 process=$2 evidence=$3
    for attempt in {1..100}; do
        if curl --disable --silent --fail "$url" > "$evidence"; then
            return
        fi
        kill -0 "$process" || return 1
        sleep 0.5
    done
    return 1
}

"$llama" -m "$EW_ROOT/assets/P056/Qwen3.5-0.8B-Q4_0.gguf" --alias local-qwen \
    --host 127.0.0.1 --port 8080 -ngl 0 -np 1 -t 4 -c 2048 -n 48 --temp 0 \
    --no-mmproj --reasoning off > "$EW_RUN_DIR/llama.log" 2>&1 &
llama_pid=$!
trap 'kill "$llama_pid" ${speech_pid:-} 2>/dev/null || true; wait 2>/dev/null || true' EXIT
wait_http http://127.0.0.1:8080/health "$llama_pid" "$EW_RUN_DIR/llama-health.json"
"$envdir/bin/speech-to-speech" serve --host 127.0.0.1 --port 8765 --device cpu \
    --stt faster-whisper --faster_whisper_stt_model_name "$EW_ROOT/assets/P053/tiny-en-ct2" \
    --faster_whisper_stt_compute_type int8 --faster_whisper_stt_gen_language en \
    --llm_backend responses-api --model_name local-qwen --responses_api_base_url http://127.0.0.1:8080/v1 \
    --responses_api_api_key local-test --responses_api_reasoning_effort '' \
    --init_chat_prompt 'Speak in one short English sentence. Respond briefly and naturally to the user.' \
    --tts kokoro --kokoro_voice af_heart --kokoro_lang_code a --tts_supported_languages en \
    --stt_supported_languages en --torch_num_threads 3 --no_smart_turn \
    --min_silence_ms 280 --thresh 0.50 > "$EW_RUN_DIR/server.log" 2>&1 &
speech_pid=$!
wait_http http://127.0.0.1:8765/v1/realtime/capabilities "$speech_pid" "$EW_RUN_DIR/capabilities.json"
"$python" "$client" "$@"
