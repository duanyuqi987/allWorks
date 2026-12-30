#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
(( $# == 4 || $# == 5 )) || { printf 'usage: fetch-one.sh Wxx Pxxx refs/tags/TAG|refs/heads/BRANCH COMMIT [SUFFIX]\n' >&2; exit 2; }
week=$1
project=$2
ref=$3
commit=$4
suffix=${5:-}
[[ "$week" =~ ^W[0-9]{2}$ && "$project" =~ ^P[0-9]{3}$ ]]
[[ "$commit" =~ ^[0-9a-f]{40}$ && "$ref" =~ ^refs/(tags|heads)/ ]]
[[ -z "$suffix" || "$suffix" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]
git check-ref-format "$ref"
url=$(awk -F '\t' -v w="$week" -v p="$project" '$1 == w && $2 == p {print $3}' "$root/state/queue.tsv")
[[ "$url" =~ ^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.git$ ]]
parent="$root/upstream/$week"
dest="$parent/$project"
if [[ -n "$suffix" ]]; then
    dest+="-$suffix"
fi
mkdir -p -- "$parent"
exec 9>"$parent/.$project.fetch.lock"
flock -x 9

if [[ -e "$dest" || -L "$dest" ]]; then
    [[ ! -L "$dest" && "$(git -C "$dest" rev-parse --show-toplevel)" == "$dest" ]]
    [[ "$(git -C "$dest" remote get-url origin)" == "$url" ]]
    [[ "$(git -C "$dest" rev-parse HEAD)" == "$commit" ]]
    [[ -z "$(git -C "$dest" status --porcelain)" ]]
    printf '%s already at %s\n' "$dest" "$commit"
    exit 0
fi

staging=$(mktemp -d "$parent/.$project.fetch.XXXXXX")
git -C "$staging" init --quiet
git -C "$staging" remote add origin "$url"
export GIT_TERMINAL_PROMPT=0 GIT_LFS_SKIP_SMUDGE=1
timeout --kill-after=10s 1200s git -C "$staging" \
    -c fetch.recurseSubmodules=false fetch --depth=1 --no-tags origin "$ref"
[[ "$(git -C "$staging" rev-parse 'FETCH_HEAD^{commit}')" == "$commit" ]]
git -C "$staging" -c core.hooksPath=/dev/null checkout --quiet --detach "$commit"
mv -T --no-clobber -- "$staging" "$dest"
[[ ! -e "$staging" && "$(git -C "$dest" rev-parse HEAD)" == "$commit" ]]
printf '%s %s\n' "$dest" "$commit"
