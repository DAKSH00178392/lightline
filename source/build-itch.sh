#!/bin/sh
# Builds the itch.io upload: itch/lightline-itch.zip, with index.html at the top of the zip.
# itch.io runs the game in a frame on its own servers, so this version leaves out the parts that only work
# on the main website (the installable-app manifest and the offline service worker).
cd "$(dirname "$0")"
OUT="${OUT:-..}"
SRC="${SRC:-$OUT}"            # where the icons are
mkdir -p itch/game
{
  cat <<'HEAD'
<!doctype html>
<html lang="en">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#05060c">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
HEAD
  cat lightline.html
  printf '\n</html>\n'
} > itch/game/index.html
cp "$SRC/favicon-32.png" itch/game/
rm -f itch/lightline-itch.zip
python - <<'PY'
import zipfile, os
with zipfile.ZipFile('itch/lightline-itch.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir('itch/game')):
        z.write(os.path.join('itch/game', f), f)
print('built itch/lightline-itch.zip:', ', '.join(sorted(os.listdir('itch/game'))), f"({os.path.getsize('itch/lightline-itch.zip')} bytes)")
PY
