#!/bin/bash
# Builds a portable Windows 7 folder into dist/Katib-win7.zip (no Python install needed).
# Windows 7 can only run Python <= 3.8, so this bundles Python 3.8.10 + Django 4.2
# (see tools/requirements-win7.txt). Both 64-bit and 32-bit Python are included;
# Katib.bat picks the right one. The regular build (build_windows.sh) is unchanged.
# Run from macOS/Linux: ./tools/build_windows7.sh
set -euo pipefail
PYVER=3.8.10
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$ROOT/dist/build-win7"; OUT="$WORK/Katib"
rm -rf "$WORK"; mkdir -p "$OUT"

# arch folder:embed-suffix:wheel-platform
for spec in "python:amd64:win_amd64" "python32:win32:win32"; do
  IFS=: read -r DIR EMB PLAT <<< "$spec"
  ZIP="$ROOT/dist/python-$PYVER-embed-$EMB.zip"
  [ -f "$ZIP" ] || curl -sSfL -o "$ZIP" "https://www.python.org/ftp/python/$PYVER/python-$PYVER-embed-$EMB.zip"
  mkdir -p "$OUT/$DIR"; unzip -q "$ZIP" -d "$OUT/$DIR"

  WH="$WORK/wheels-$PLAT"; mkdir -p "$WH"
  python3 -m pip download -q -r "$ROOT/tools/requirements-win7.txt" -d "$WH" \
    --platform "$PLAT" --python-version 3.8 --implementation cp --only-binary=:all:
  SP="$OUT/$DIR/Lib/site-packages"; mkdir -p "$SP"
  for w in "$WH"/*.whl; do unzip -oq "$w" -d "$SP"; done
  printf 'python38.zip\r\n.\r\nLib\\site-packages\r\n..\\app\r\nimport site\r\n' > "$OUT/$DIR/python38._pth"
done

mkdir -p "$OUT/app"
cd "$ROOT"
git ls-files | grep -vE '^(run\.bat|README\.md|\.gitignore|tools/)' | while read -r f; do
  mkdir -p "$OUT/app/$(dirname "$f")"; cp "$f" "$OUT/app/$f"
done
cp tools/Katib7.bat "$OUT/Katib.bat"
cp tools/README-win7.txt "$OUT/README.txt"

rm -f "$ROOT/dist/Katib-win7.zip"
(cd "$WORK" && zip -qr "$ROOT/dist/Katib-win7.zip" Katib)
echo "Done: $ROOT/dist/Katib-win7.zip"
