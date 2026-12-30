#!/bin/sh
# Copia la app web a los assets de Android, con las fuentes incluidas (funciona sin internet).
set -e
cd "$(dirname "$0")/.."
W=android/app/src/main/assets/www
rm -rf "$W"; mkdir -p "$W"
cp recetas.json "$W/"
cp -r app-www/fonts app-www/fonts.css "$W/"
python3 - "$W/index.html" <<'PY'
import re,sys
s=open('index.html').read()
s=re.sub(r'<link rel="preconnect"[^>]*>\n','',s)
s=re.sub(r'<link href="https://fonts.googleapis.com[^>]*>','<link rel="stylesheet" href="fonts.css">',s)
assert 'fonts.googleapis' not in s
open(sys.argv[1],'w').write(s)
PY
echo "www listo en $W"
