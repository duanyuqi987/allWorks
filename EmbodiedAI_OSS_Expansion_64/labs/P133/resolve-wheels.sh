#!/usr/bin/env bash
set -euo pipefail
# Resolve the fixed-source read-only tool dependencies without installing.
base=${P133_PYTHON_BASE:-/home/ps/anaconda3/envs/lanyue-vla-dev}
export NO_PROXY=pypi.org,files.pythonhosted.org no_proxy=pypi.org,files.pythonhosted.org
exec "$base/bin/python" -m pip --isolated install \
    --disable-pip-version-check --dry-run --ignore-installed --no-cache-dir --only-binary=:all: \
    --index-url https://pypi.org/simple --find-links "$EW_ROOT/assets/P132" \
    --constraint "$EW_ROOT/envs/P133/reuse-constraints.txt" --report "$EW_RUN_DIR/pip-plan.json" \
    langchain==0.3.23 langchain-community==0.3.21 langchain-core==0.3.53 langchain-openai==0.3.14 \
    langchain-text-splitters==0.3.8 packaging==24.2 PyYAML==6.0.1 "python-dotenv>=1.0.1" "pillow>=10.4.0" \
    "numpy>=1.26.4" rich cffi pytest==8.4.2
