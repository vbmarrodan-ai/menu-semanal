# Menú semanal — notas técnicas

## Estructura

```
index.html            App completa (HTML + CSS + JS sin compilar). Es la página web y también lo que va dentro del APK.
recetas.json          Recetario generado (no editar a mano): recetas, secciones del súper, precios.
data/recetas_[abc].py Recetas fuente, para 2 personas. Formato explicado al principio de recetas_a.py.
data/extras.py        Precios aproximados (€/kg, €/l o €/ud) y adaptaciones de olla exprés (ox) y air fryer (af).
data/build.py         Valida y genera recetas.json (ingredientes vetados, secciones, precios, tiempos).
app-www/              Fuentes Figtree y Young Serif para el APK (sin internet).
android/              Proyecto Android: un WebView que carga assets/www con WebViewAssetLoader.
tool/preparar_www.sh  Copia index.html, recetas.json y fuentes a android/app/src/main/assets/www.
tool/iconos.js        Genera los iconos de Android a partir del logo SVG de index.html (Playwright).
```

## Comandos

```
cd data && python3 build.py          # tras cambiar recetas, precios o adaptaciones → recetas.json
./tool/preparar_www.sh               # antes de compilar el APK
cd android && ANDROID_HOME=/opt/sdk/android gradle --no-daemon assembleRelease
# → android/app/build/outputs/apk/release/app-release.apk
```

Entorno: Gradle 8.14.3 (`/opt/gradle-8.14.3`), Java 21, SDK de Android en `/opt/sdk/android` (si falta:
`cmdline-tools` de `dl.google.com`, `platforms;android-35`, `build-tools;35.0.0`, `platform-tools`), y crear
`android/local.properties` con `sdk.dir=/opt/sdk/android`.

## APK, versión y firma

- Paquete `es.menusemanal.app`. Versión actual **1.0.3** (`versionCode 4`); subir ambos en
  `android/app/build.gradle` en cada APK nuevo.
- **Firma:** `/root/.android/menu-semanal-firma.keystore` (alias `menusemanal`, SHA-256
  `68:E6:32:7A:6A:2E:D3:40:51:B7:05:50:18:13:ED:A7:2C:F2:B1:5D:3C:26:B2:7F:1A:83:93:36:4E:57:AB:92`). La
  usuaria guarda una copia del archivo y su contraseña. En un entorno nuevo, pedirle los dos y crear
  `android/key.properties` (`storeFile`, `storePassword`, `keyAlias`, `keyPassword`) **antes** de compilar;
  con otra firma el APK no se instala encima (habría que desinstalar y se perderían los datos).
- El puente `window.Android` (MainActivity.java) da `share(texto)` y `copy(texto)`; la página define
  `window.appBack()` para el botón atrás.

## Web (claude.ai)

- Artefacto `d156c9d4-fb3c-4d8a-821d-43c322c07070` (público). Se publica `index.html` y `recetas.json`.
  Capacidades: `db` (colecciones `semanas/<lunes AAAA-MM-DD>`, `recetas/<id>`, documento `ajustes/main`),
  `sample` (inventar recetas) y `ui`.
- Sin `db` (APK o sin sesión) todo se guarda en `localStorage` con la clave `menuSemanal.v1`. Mantener las
  claves e ids para no perder lo guardado.
- Sincronización: mientras una escritura propia no está confirmada (`pend`), o si la nube rechaza escrituras
  (`wfail`), manda lo local; solo se redibuja si los datos cambian (en iPhone un redibujado pierde toques).

## Convenciones

- Textos de la interfaz, comentarios y commits en español.
- No usar `light-dark()` ni otras novedades de CSS: el WebView de algunos Android y Safari antiguos no las
  entienden (botones y ventanas salían transparentes). Los colores del tema van en variables `--xN`.
- Gustos de casa (no proponer nunca): lentejas, salsas de curry, setas, berenjena, alcachofa, coliflor,
  brócoli, coles de Bruselas, cacahuete. Pescado con moderación (salmón, anchoas, merluza).
