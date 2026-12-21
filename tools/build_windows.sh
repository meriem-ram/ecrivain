#!/bin/bash
# Builds a portable Windows folder (no Python install needed) into dist/Katib.zip.
# Run from macOS/Linux: ./tools/build_windows.sh
set -euo pipefail
PYVER=3.13.11
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$ROOT/dist/build"; OUT="$WORK/Katib"
rm -rf "$WORK"; mkdir -p "$OUT/python" "$WORK/wheels"

ZIP="$ROOT/dist/python-$PYVER-embed-amd64.zip"
[ -f "$ZIP" ] || curl -sSfL -o "$ZIP" "https://www.python.org/ftp/python/$PYVER/python-$PYVER-embed-amd64.zip"
unzip -q "$ZIP" -d "$OUT/python"

TAG="${PYVER%.*}"; TAG="${TAG/./}"   # 3.13.11 -> 313
python3 -m pip download -q -r "$ROOT/requirements.txt" tzdata -d "$WORK/wheels" \
  --platform win_amd64 --python-version "${PYVER%.*}" --implementation cp --only-binary=:all:
SP="$OUT/python/Lib/site-packages"; mkdir -p "$SP"
for w in "$WORK"/wheels/*.whl; do unzip -oq "$w" -d "$SP"; done
printf 'python%s.zip\r\n.\r\nLib\\site-packages\r\n..\\app\r\nimport site\r\n' "$TAG" > "$OUT/python/python$TAG._pth"

mkdir -p "$OUT/app"
cd "$ROOT"
git ls-files | grep -vE '^(run\.bat|README\.md|\.gitignore|tools/)' | while read -r f; do
  mkdir -p "$OUT/app/$(dirname "$f")"; cp "$f" "$OUT/app/$f"
done
cp tools/Katib.bat tools/README.txt "$OUT/"

rm -f "$ROOT/dist/Katib.zip"
(cd "$WORK" && zip -qr "$ROOT/dist/Katib.zip" Katib)
echo "Done: $ROOT/dist/Katib.zip"
