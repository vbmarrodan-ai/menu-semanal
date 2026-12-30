import json, sys
sys.path.insert(0,'.')
from parse import R, parse_ing, parse_steps
from extras import P as PRICES, T as TIPS
S = {
'Fruta y verdura':'cebolla|cebolla morada|ajo|tomate|tomate pera|tomate maduro|tomate cherry|pimiento rojo|pimiento verde|zanahoria|patata|patata grande|calabacín|puerro|apio|espinacas frescas|lechuga|lechuga romana|pepino|limón|lima|naranja|calabaza|judías verdes|judías verdes planas|perejil|cilantro|albahaca|hierbabuena|eneldo|salvia|romero|uvas|plátano|plátano macho|pera|aguacate|cebolleta|repollo|boniato|canónigos|brotes de soja|jengibre|hierba limón|espárragos trigueros|pimiento de Padrón|maíz|guascas o tomillo|ají amarillo|jalapeño|guindilla',
'Carne':'morcillo de ternera|muslo de pollo|tocino|chorizo|morcilla|hueso de jamón|chorizo asturiano|morcilla asturiana|panceta|contramuslos de pollo|pollo troceado|carne picada mixta|ternera para guisar|lomo de cerdo en filetes|lomo de cerdo|cuarto trasero de pollo|secreto ibérico|costilla de cerdo|morcilla de cebolla|pechuga de pollo|carne picada de ternera|guanciale|hígado de pollo|ternera en tiras|panceta de cerdo|carne picada de cerdo|ternera picada|ternera en láminas finas|pollo picado|muslos de pollo|costillar de cerdo|paletilla de cerdo|bacon|solomillo de ternera|falda de ternera|ternera|chorizo criollo|magro de cerdo|chuletas de cerdo|solomillo de cerdo|alitas de pollo|salchichas frescas|carrillada de cerdo',
'Pescado':'merluza en lomos|lomo de salmón|salmón ahumado|gambas peladas|anchoas|atún',
'Charcutería y quesos':'jamón serrano|jamón york|queso|queso rallado|queso emmental rallado|queso feta|queso parmesano|queso pecorino|mozzarella rallada|mozzarella fresca|ricotta|queso cheddar|queso cheddar rallado|queso para fundir|queso fresco|quesito|halloumi',
'Lácteos y huevos':'huevo|yema huevo|leche|leche entera|mantequilla|nata para cocinar|yogur griego|yogur natural|nata agria',
'Panadería':'pan|pan del día anterior|pan de pita|pan de hamburguesa|pan de molde|pan naan|pan de hogaza|tostada de maíz|tortilla de maíz|tortilla de trigo|tortilla de trigo grande|totopos de maíz',
'Pasta, arroz y legumbres':'garbanzos secos|fabes|garbanzos cocidos|alubias blancas cocidas|fideos finos|arroz redondo|arroz bomba|arroz basmati|arroz largo|arroz arborio|arroz jazmín|arroz jazmín cocido|arroz largo cocido|arroz glutinoso tostado|macarrones|espaguetis|lasaña|trofie o espirales|bucatini|ñoquis de patata|pasta pequeña|canelones|pasta corta|tallarines|fideos yakisoba|fideos ramen|fideos de arroz|fideos de huevo|cuscús|quinoa|alubias rojas cocidas|frijoles negros cocidos|harina de maíz precocida|harina de garbanzo|harina de fuerza|judiones cocidos|fideos de batata',
'Conservas, caldos y salsas':'tomate triturado|tomate frito|aceitunas sin hueso|aceitunas negras|aceitunas verdes|pimiento asado|mayonesa|piña en almíbar|kétchup|mostaza|salsa barbacoa|salsa César|maíz dulce|tahini|pasta de tamarindo|leche de coco|caldo de verduras|caldo de pollo|caldo de carne|caldo de pescado|caldo de cocido|caldo dashi|salsa de soja|salsa de ostras|salsa de pescado|salsa yakisoba|salsa tonkatsu|mirin|miso|gochujang|vinagre de arroz|aceite de sésamo|sriracha|salsa Worcestershire|alcaparras|chile chipotle|salsa agridulce|salsa pico de gallo|salsa de yogur o chutney de mango|pepinillo|miel|vino blanco|vino tinto|chile guajillo|achiote|zumo de piña|ñora',
'Frutos secos':'almendras crudas|piñones|anacardos|nueces|sésamo|ciruelas pasas',
'Congelados y masas':'guisantes congelados|guisantes|masa quebrada|pasta filo|gyoza|empanadilla grande|panko|pan rallado|tofu firme|levadura seca|tortellini de carne|masa de empanada',
'Despensa y especias':'sal|sal en escamas|aceite de oliva|aceite de girasol|pimienta negra|azúcar|azúcar moreno|vinagre|harina|maicena|agua|pimentón dulce|pimentón de la Vera|pimentón ahumado|azafrán|laurel|orégano|comino|canela|nuez moscada|ras el hanout|garam masala|cúrcuma|chile en polvo|ajo en polvo|anís estrellado|cardamomo',
}
sec = {}
for k,v in S.items():
    for n in v.split('|'): sec[n]=k
BAN = ['lentej','curry','seta','champi','berenjena','alcachofa','coliflor','brócoli','brocoli','bruselas','cacahuet','maní']
out=[]; missing=set(); probs=[]
for (id,name,cui,base,mins,dif,cost,tags,when,nut,ings,steps) in R:
    I=[parse_ing(l) for l in ings.strip().split('\n')]
    for q,u,n in I:
        if n not in sec: missing.add(n)
        for b in BAN:
            if b in n.lower(): probs.append((id,n))
    St=parse_steps(steps)
    for b in BAN:
        if b in (name+steps).lower() and 'sin cacahuete' not in (name+steps).lower() and 'en lugar de cacahuete' not in steps: probs.append((id,'texto:'+b))
    s=sum(x[1] for x in St)
    if abs(s-mins)>max(10,mins*0.25): probs.append((id,f'tiempo {mins} vs pasos {s}'))
    out.append({'id':id,'n':name,'c':cui,'b':base,'t':mins,'d':dif,'$':cost,'v':'v' in tags,'p':'p' in tags,'f':'f' in tags,
      'm':when,'ap':TIPS.get(id,[]),'k':nut[0],'pr':nut[1],'hc':nut[2],'gr':nut[3],'i':I,'s':St})
print('recetas',len(out)); print('sin sección',missing); print('avisos',probs)
from collections import Counter
print(Counter(o['c'] for o in out)); print('veg',sum(o['v'] for o in out),'pescado',sum(o['p'] for o in out))
noprice=sorted({x[2] for o in out for x in o['i'] if x[2] not in PRICES and sec.get(x[2])!='Despensa y especias'})
print('sin precio',noprice); print('tips desconocidos',[k for k in TIPS if k not in {o['id'] for o in out}])
json.dump({'sections':list(S.keys()),'sec':sec,'price':PRICES,'recipes':out},open('../recetas.json','w'),ensure_ascii=False,separators=(',',':'))
