#!/bin/sh
# Monta la app instalable para iPhone (web app de pantalla de inicio) en pwa-dist/.
# La publica en GitHub Pages el flujo .github/workflows/pages.yml.
set -e
cd "$(dirname "$0")/.."
D=pwa-dist
rm -rf "$D"; mkdir -p "$D"
cp recetas.json "$D/"
cp -r app-www/fonts app-www/fonts.css app-www/manifest.webmanifest app-www/icon-*.png "$D/"
VERSION=$(git rev-parse --short HEAD 2>/dev/null || date +%s)-$(date +%Y%m%d%H%M)
FONTS=$(cd "$D" && ls fonts | sed "s/.*/'fonts\/&'/" | paste -sd, -)
sed "s|menu-VERSION|menu-$VERSION|; s|FONTS|$FONTS|" app-www/sw.js > "$D/sw.js"
python3 - "$D/index.html" <<'PY'
import re,sys
s=open('index.html').read()
s=re.sub(r'<link rel="preconnect"[^>]*>\n','',s)
s=re.sub(r'<link href="https://fonts.googleapis.com[^>]*>','<link rel="stylesheet" href="fonts.css">',s)
s=s.replace('<meta name="viewport" content="width=device-width,initial-scale=1">',
 '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
 '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
 '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
 '<meta name="apple-mobile-web-app-title" content="Menú semanal">\n<meta name="theme-color" content="#d83a26">\n'
 '<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icon-180.png">\n'
 '<script>window.MENU_PWA=true</script>',1)
s=s.replace('</body>','<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js")</script>\n</body>',1)
assert 'fonts.googleapis' not in s and 'MENU_PWA=true' in s and 'serviceWorker' in s
open(sys.argv[1],'w').write(s)
PY
echo "App de iPhone lista en $D (versión $VERSION)"
