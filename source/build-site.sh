#!/bin/sh
# Builds the website in site/ from the game page (lightline.html):
#   site/index.html  the game wrapped as a standalone, installable web page
#   site/sw.js       the service worker, stamped with a fresh version so installed copies update
#   site/source/     the source files themselves, so the GitHub repository holds the whole project
# Icons (site/icon-*.png, favicon, apple-touch-icon) come from make-icons.py, made from logo.jpg; site/manifest.webmanifest is edited by hand.
cd "$(dirname "$0")"
OUT="${OUT:-..}"
{
  cat <<'HEAD'
<!doctype html>
<html lang="en">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#05060c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="description" content="Lightline: a 3D neon light-cycle arena. Ride, cut rivals off, and play online with friends using a room code.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
HEAD
  cat lightline.html
  cat <<'TAIL'

<script>
// register the service worker (makes the game installable and able to start offline)
if ('serviceWorker' in navigator) {
  const reg = () => navigator.serviceWorker.register('sw.js').catch(() => {});
  if (document.readyState === 'complete') reg(); else addEventListener('load', reg);
}
</script>
</html>
TAIL
} > "$OUT/index.html"
sed "s/__VERSION__/$(date +%Y%m%d%H%M%S)/" sw.template.js > "$OUT/sw.js"
# keep a copy of the sources in the repository (paths adjusted to build into the repository root)
if [ "$OUT" = "site" ]; then
  mkdir -p site/source
  cp lightline.html sw.template.js site/source/
  sed 's|^OUT="${OUT:-site}"|OUT="${OUT:-..}"|' build-site.sh > site/source/build-site.sh
  sed "s|^OUT = os.path.join(here, 'site')|OUT = os.path.join(here, '..')|" make-icons.py > site/source/make-icons.py
  cp logo.jpg site/source/
  sed 's|^OUT="${OUT:-site}"|OUT="${OUT:-..}"|' build-itch.sh > site/source/build-itch.sh
fi
echo "built $OUT/index.html ($(wc -c < "$OUT/index.html") bytes) and $OUT/sw.js"
