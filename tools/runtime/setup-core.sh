#!/bin/zsh
# Explicit authorized setup. The launcher and ordinary reads never call this.
set -eu
project_root="${0:A:h:h:h}"
host_python=/opt/homebrew/bin/python3.12
[[ "$(/usr/bin/uname -s)" == Darwin && "$(/usr/bin/uname -m)" == arm64 ]]
[[ -x "$host_python" && ! -L "$project_root/.venv" ]]
"$host_python" -I -S -B -c 'import sys; assert sys.version_info[:2] == (3, 12)'
if [[ ! -e "$project_root/.venv" ]]; then
  "$host_python" -m venv "$project_root/.venv"
fi
"$project_root/.venv/bin/python" -I -B -c \
  'import pathlib,sys; assert sys.version_info[:2] == (3,12); assert pathlib.Path(sys.prefix) == pathlib.Path(sys.argv[1]); assert sys.prefix != sys.base_prefix' \
  "$project_root/.venv"
"$project_root/.venv/bin/python" -I -m pip install --disable-pip-version-check \
  --no-cache-dir --no-deps --only-binary=:all: --require-hashes \
  -r "$project_root/tools/runtime/requirements-core.txt"
"$project_root/.venv/bin/python" -I -B -c \
  'import json,platform,sys,pymupdf; print(json.dumps({"executable":sys.executable,"python":platform.python_version(),"platform":platform.platform(),"PyMuPDF":pymupdf.__version__}))'
