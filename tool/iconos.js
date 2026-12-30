// Genera los iconos de Android a partir del logo SVG de index.html.
const {chromium}=require('playwright');const fs=require('fs');
const html=fs.readFileSync(__dirname+'/../index.html','utf8');
const svg=html.match(/<svg viewBox="0 0 100 100" aria-hidden="true">[\s\S]*?<\/svg>/)[0].replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" ');
const res=__dirname+'/../android/app/src/main/res/';
const dens={mdpi:1,hdpi:1.5,xhdpi:2,xxhdpi:3,xxxhdpi:4};
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [d,f] of Object.entries(dens)){
 fs.mkdirSync(res+'mipmap-'+d,{recursive:true});
 const fg=Math.round(108*f), lg=Math.round(48*f);
 // primer plano del icono adaptable: logo centrado en la zona segura
 await p.setViewportSize({width:fg,height:fg});
 await p.setContent(`<body style="margin:0;background:transparent"><div style="position:absolute;left:21%;top:21%;width:58%;height:58%">${svg}</div></body>`);
 await p.screenshot({path:res+`mipmap-${d}/ic_launcher_foreground.png`,omitBackground:true});
 // icono clásico (Android antiguo)
 await p.setViewportSize({width:lg,height:lg});
 await p.setContent(`<body style="margin:0;background:transparent"><div style="width:${lg}px;height:${lg}px;border-radius:22%;background:#d83a26;display:grid;place-items:center"><div style="width:78%;height:78%">${svg}</div></div></body>`);
 await p.screenshot({path:res+`mipmap-${d}/ic_launcher.png`,omitBackground:true});
}
// iconos de la app de iPhone (y web instalable): cuadrado rojo a sangre, iOS redondea las esquinas
for(const n of [180,192,512]){await p.setViewportSize({width:n,height:n});
 await p.setContent(`<body style="margin:0"><div style="width:${n}px;height:${n}px;background:#d83a26;display:grid;place-items:center"><div style="width:66%;height:66%">${svg}</div></div></body>`);
 await p.screenshot({path:__dirname+`/../app-www/icon-${n}.png`});}
await p.setViewportSize({width:512,height:512});
await p.setContent(`<body style="margin:0"><div style="width:512px;height:512px;background:#d83a26;display:grid;place-items:center"><div style="width:70%;height:70%">${svg}</div></div></body>`);
await p.screenshot({path:__dirname+'/../icono-512.png'});
await b.close()})();
