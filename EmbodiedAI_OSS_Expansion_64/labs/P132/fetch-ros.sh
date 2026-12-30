#!/usr/bin/env bash
set -euo pipefail
# 校验发布包后解压到项目私有前缀，供系统 Python 3.10 使用。
destination="$EW_ROOT/envs/P132/ros-overlay"
archives="$EW_ROOT/assets/P132"
mkdir -p "$destination" "$archives"

while IFS=$'\t' read -r package version bytes sha256 url; do
    artifact="$archives/${url##*/}"
    if [[ ! -f "$artifact" ]]; then
        curl -fLsS --proto '=https' --max-time 40 --retry 2 "$url" -o "$artifact.incoming"
        [[ $(stat -c %s "$artifact.incoming") == "$bytes" ]]
        printf '%s  %s\n' "$sha256" "$artifact.incoming" | sha256sum --check --status
        mv -T "$artifact.incoming" "$artifact"
    fi
    printf '%s  %s\n' "$sha256" "$artifact" | sha256sum --check --status
    dpkg-deb -x "$artifact" "$destination"
    printf '%s\t%s\t%s\n' "$package" "$version" "$sha256"
done < "$EW_LAB/ros-debs.lock"
