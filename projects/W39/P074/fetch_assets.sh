#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
base=https://paddle-model-ecology.bj.bcebos.com/paddlex
destination="$EW_ROOT/assets/P074"
mkdir -p "$destination"
for item in PP-OCRv6_tiny_det PP-OCRv6_tiny_rec; do
    name="${item}_infer.tar"
    if [[ ! -s "$destination/$name" ]]; then
        curl -fLsS --retry 1 --max-time 120 "$base/official_inference_model/paddle3.0.0/$name" \
            -o "$EW_RUN_DIR/$name"
        tar -tf "$EW_RUN_DIR/$name" > "$EW_RUN_DIR/$item.members.txt"
        mv -T --no-clobber "$EW_RUN_DIR/$name" "$destination/$name"
    fi
done
if [[ ! -s "$destination/general_ocr_002.png" ]]; then
    curl -fLsS --retry 1 --max-time 100 "$base/imgs/demo_image/general_ocr_002.png" \
        -o "$EW_RUN_DIR/general_ocr_002.png"
    mv -T --no-clobber "$EW_RUN_DIR/general_ocr_002.png" "$destination/general_ocr_002.png"
fi
sha256sum "$destination/"{PP-OCRv6_tiny_det_infer.tar,PP-OCRv6_tiny_rec_infer.tar,general_ocr_002.png} \
    | tee "$EW_RUN_DIR/assets.sha256"
