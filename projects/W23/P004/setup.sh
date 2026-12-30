#!/usr/bin/env bash
set -euo pipefail
# 在课程目录中准备 INAV 的 Ruby 配置生成器和已锁定源码。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P004/$rev"
src="$EW_ROOT/cache/P004/$rev"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" checkout --detach "$rev"
fi
pkg_dir="$EW_ROOT/assets/P004/debs"
mkdir -p "$install/bin" "$pkg_dir"
cd "$pkg_dir"
if [[ ! -x "$install/usr/bin/ruby3.0" ]]; then
    /usr/bin/python3 "$EW_ROOT/projects/W23/P004/deb-root.py" "$install" "$pkg_dir" \
        ruby3.0 libruby3.0 rubygems-integration
fi
sha256sum ./*.deb > "$EW_RUN_DIR/inputs.sha256"
cat > "$install/bin/ruby" <<'WRAPPER'
#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd -P)
export LD_LIBRARY_PATH="$root/usr/lib/x86_64-linux-gnu"
export RUBYLIB="$root/usr/lib/ruby/3.0.0:$root/usr/lib/x86_64-linux-gnu/ruby/3.0.0"
exec "$root/usr/bin/ruby3.0" --disable-gems "$@"
WRAPPER
chmod u+x "$install/bin/ruby"
"$install/bin/ruby" -r yaml -r shellwords -e 'puts RUBY_DESCRIPTION; puts YAML.load("status: ok")'
