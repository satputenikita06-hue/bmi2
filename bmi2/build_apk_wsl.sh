#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [ -f ".venv-wsl/bin/activate" ]; then
  source .venv-wsl/bin/activate
fi

echo "Verifying buildozer.spec..."
grep -E "^(requirements|source.include_exts|orientation) =" buildozer.spec

buildozer android clean
buildozer -v android debug

echo "APK output(s):"
ls -1 bin/*.apk
