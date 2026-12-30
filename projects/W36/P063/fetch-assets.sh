#!/usr/bin/env bash
set -euo pipefail
umask 022
cache="$EW_ROOT/cache/P063"
assets="$EW_ROOT/assets/P063"
vad_rev=7e30209a3e901f9842f81b225f3e93d8199902b1
nltk_rev=550b6625bcef1f2abff2ff770a5a0d272c9c6b2a
kokoro_rev=f3ff3571791e39611d31c381e3a41a3af07b4987
vad="$cache/torch/hub/snakers4_silero-vad_master"
nltk="$cache/nltk"
kokoro="$cache/hf/hub/models--hexgrad--Kokoro-82M"
download() {
    local url=$1 file=$2
    mkdir -p "$(dirname "$file")"
    if [[ ! -s "$file" ]]; then
        curl --disable --silent --show-error --fail --location --retry 2 --max-time 50 "$url" -o "$file.part"
        mv "$file.part" "$file"
    fi
}
for name in hubconf.py LICENSE src/silero_vad/__init__.py src/silero_vad/model.py \
    src/silero_vad/utils_vad.py src/silero_vad/data/__init__.py src/silero_vad/data/silero_vad.jit; do
    download "https://raw.githubusercontent.com/snakers4/silero-vad/$vad_rev/$name" "$vad/$name"
done
for name in tokenizers/punkt_tab taggers/averaged_perceptron_tagger_eng; do
    download "https://raw.githubusercontent.com/nltk/nltk_data/$nltk_rev/packages/$name.zip" "$nltk/$name.zip"
    /usr/bin/python3 -m zipfile -t "$nltk/$name.zip"
    /usr/bin/python3 -m zipfile -e "$nltk/$name.zip" "$(dirname "$nltk/$name")"
done
chmod -R go-w "$nltk"
mkdir -p "$kokoro/refs" "$kokoro/snapshots/$kokoro_rev/voices"
printf '%s' "$kokoro_rev" > "$kokoro/refs/main"
for name in config.json kokoro-v1_0.pth voices/af_heart.pt; do
    ln -sfn "$EW_ROOT/assets/P059/$name" "$kokoro/snapshots/$kokoro_rev/$name"
done
sha256sum "$vad/src/silero_vad/data/silero_vad.jit" "$vad/LICENSE" \
    "$nltk/tokenizers/punkt_tab.zip" "$nltk/taggers/averaged_perceptron_tagger_eng.zip" \
    "$kokoro/snapshots/$kokoro_rev/config.json" "$kokoro/snapshots/$kokoro_rev/kokoro-v1_0.pth" \
    "$kokoro/snapshots/$kokoro_rev/voices/af_heart.pt" "$EW_ROOT/assets/P053/tiny-en-ct2/model.bin" \
    "$EW_ROOT/assets/P056/Qwen3.5-0.8B-Q4_0.gguf" > "$EW_RUN_DIR/inputs.sha256"
