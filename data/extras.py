# Precios aproximados de Mercadona y Simply en Logroño (La Rioja), 2026. (precio, por 'kg'|'l'|'ud', gramos por unidad opcional)
P = {}
def p(spec):
    for line in spec.strip().split('\n'):
        name, rest = line.split('=')
        parts = rest.split()
        P[name.strip()] = [float(parts[0]), parts[1]] + ([float(parts[2])] if len(parts) > 2 else [])
p("""
cebolla=0.22 ud 150
cebolla morada=0.30 ud 150
ajo=6 kg
tomate=0.45 ud 180
tomate pera=2.2 kg
tomate maduro=2.2 kg
tomate cherry=4 kg
pimiento rojo=0.70 ud 220
pimiento verde=0.40 ud 150
zanahoria=0.10 ud 90
patata=0.25 ud 200
patata grande=0.4 ud 350
calabacín=0.55 ud 300
puerro=0.50 ud
apio=0.25 ud
espinacas frescas=5.5 kg
lechuga=0.80 ud
lechuga romana=0.90 ud
pepino=0.40 ud
limón=0.25 ud
lima=0.35 ud
naranja=0.30 ud
calabaza=1.5 kg
judías verdes=3.5 kg
judías verdes planas=3.5 kg
perejil=0.8 ud 30
cilantro=0.9 ud 30
albahaca=1.5 ud 40
hierbabuena=0.9 ud 30
eneldo=1.2 ud 20
salvia=1.2 ud 15
romero=0.3 ud
uvas=3 kg
plátano=0.3 ud 150
plátano macho=0.8 ud
pera=0.4 ud
aguacate=0.9 ud
cebolleta=0.35 ud
repollo=1.2 ud
boniato=0.7 ud 300
canónigos=9 kg
brotes de soja=8 kg
jengibre=6 kg
hierba limón=0.6 ud
espárragos trigueros=2.0 ud
pimiento de Padrón=0.12 ud
maíz=0.8 ud
guascas o tomillo=1.0 ud
ají amarillo=0.8 ud
jalapeño=0.3 ud
guindilla=0.1 ud
morcillo de ternera=11 kg
muslo de pollo=0.90 ud 250
tocino=7 kg
chorizo=1.0 ud 100
chorizo asturiano=1.5 ud 100
morcilla=1.0 ud 150
morcilla asturiana=1.5 ud
hueso de jamón=1.5 ud
panceta=7 kg
contramuslos de pollo=7.5 kg
pollo troceado=4 kg
carne picada mixta=6.5 kg
ternera para guisar=12 kg
lomo de cerdo en filetes=7 kg
lomo de cerdo=6.5 kg
cuarto trasero de pollo=1.05 ud 350
secreto ibérico=13 kg
costilla de cerdo=6 kg
morcilla de cebolla=1.3 ud
pechuga de pollo=7 kg 200
carne picada de ternera=10.5 kg
guanciale=18 kg
hígado de pollo=5 kg
ternera en tiras=14 kg
panceta de cerdo=7 kg
carne picada de cerdo=6.5 kg
ternera picada=10.5 kg
ternera en láminas finas=14 kg
pollo picado=8 kg
muslos de pollo=3.5 kg
costillar de cerdo=6 kg
paletilla de cerdo=6 kg
bacon=10 kg
solomillo de ternera=28 kg
falda de ternera=10 kg
ternera=15 kg
chorizo criollo=1.0 ud 100
merluza en lomos=11 kg
lomo de salmón=3 ud 150
salmón ahumado=30 kg
gambas peladas=12 kg
anchoas=2.5 ud
atún=1.2 ud
jamón serrano=16 kg
jamón york=9 kg
queso=9 kg
queso rallado=8.5 kg
queso emmental rallado=9 kg
queso feta=10 kg
queso parmesano=16 kg
queso pecorino=20 kg
mozzarella rallada=7.5 kg
mozzarella fresca=0.90 ud 125
ricotta=8 kg
queso cheddar=10 kg
queso cheddar rallado=10 kg
queso para fundir=8 kg
queso fresco=5.5 kg
quesito=0.15 ud
huevo=0.22 ud 60
yema huevo=0.22 ud
leche=0.95 l
leche entera=1.0 l
mantequilla=9.5 kg
nata para cocinar=3.2 l
yogur griego=3.5 kg
yogur natural=1.8 kg
nata agria=5 kg
pan=0.55 ud 250
pan del día anterior=3 kg
pan de pita=0.30 ud
pan de hamburguesa=0.30 ud
pan de molde=2.5 kg
pan naan=0.8 ud
pan de hogaza=4 kg
tostada de maíz=0.15 ud
tortilla de maíz=0.15 ud
tortilla de trigo=0.17 ud
tortilla de trigo grande=0.30 ud
totopos de maíz=8 kg
garbanzos secos=2.2 kg
fabes=8 kg
garbanzos cocidos=2.5 kg
alubias blancas cocidas=2.5 kg
fideos finos=1.8 kg
arroz redondo=1.5 kg
arroz bomba=4 kg
arroz basmati=3 kg
arroz largo=1.4 kg
arroz arborio=3.5 kg
arroz jazmín=3 kg
arroz jazmín cocido=1.5 kg
arroz largo cocido=1.0 kg
arroz glutinoso tostado=4 kg
macarrones=1.3 kg
espaguetis=1.3 kg
lasaña=3.5 kg
trofie o espirales=2.5 kg
bucatini=3 kg
ñoquis de patata=3.5 kg
pasta pequeña=1.4 kg
canelones=5 kg
pasta corta=1.3 kg
tallarines=1.8 kg
fideos yakisoba=6 kg
fideos ramen=6 kg
fideos de arroz=5 kg
fideos de huevo=4 kg
cuscús=2 kg
quinoa=6 kg
alubias rojas cocidas=2.5 kg
frijoles negros cocidos=3 kg
harina de maíz precocida=3 kg
harina de garbanzo=4 kg
harina de fuerza=1.2 kg
tomate triturado=1.3 kg
tomate frito=2.2 kg
aceitunas sin hueso=6 kg
aceitunas negras=6 kg
aceitunas verdes=5 kg
pimiento asado=1.0 ud
mayonesa=3.5 kg
piña en almíbar=3 kg
kétchup=2.5 kg
mostaza=3.5 kg
salsa barbacoa=5 kg
salsa César=7 kg
maíz dulce=4 kg
tahini=12 kg
pasta de tamarindo=10 kg
leche de coco=3.5 l
caldo de verduras=1.1 l
caldo de pollo=1.1 l
caldo de carne=1.1 l
caldo de pescado=2 l
caldo de cocido=1.1 l
caldo dashi=3 l
salsa de soja=4.5 l
salsa de ostras=10 kg
salsa de pescado=10 l
salsa yakisoba=10 kg
salsa tonkatsu=10 kg
mirin=10 l
miso=12 kg
gochujang=15 kg
vinagre de arroz=6 l
aceite de sésamo=15 l
sriracha=10 kg
salsa Worcestershire=12 l
alcaparras=12 kg
chile chipotle=0.4 ud
salsa agridulce=5 kg
salsa pico de gallo=1.5 ud
salsa de yogur o chutney de mango=2 ud
pepinillo=0.15 ud
miel=8 kg
vino blanco=2 l
vino tinto=2 l
chile guajillo=0.3 ud
achiote=15 kg
zumo de piña=1.5 l
ñora=0.3 ud
almendras crudas=11 kg
piñones=40 kg
anacardos=13 kg
nueces=9 kg
sésamo=8 kg
guisantes congelados=2.2 kg
guisantes=2.2 kg
masa quebrada=1.2 ud
pasta filo=7 kg
gyoza=10 kg
empanadilla grande=10 kg
panko=5 kg
pan rallado=1.5 kg
tofu firme=6 kg
levadura seca=20 kg
magro de cerdo=7 kg
chuletas de cerdo=0.90 ud 180
solomillo de cerdo=3.75 ud 500
alitas de pollo=4 kg
salchichas frescas=0.30 ud 60
carrillada de cerdo=10 kg
halloumi=13 kg
judiones cocidos=6.5 kg
fideos de batata=8 kg
tortellini de carne=6.4 kg
masa de empanada=1.3 ud 300
ciruelas pasas=7 kg
""")

# Adaptaciones: (aparato, minutos totales, cómo)
T = {}
def t(id, a, mins, txt): T.setdefault(id, []).append({'a': a, 't': mins, 'x': txt})
t('fabada','ox',55,'Pon las fabes remojadas con el compango y agua fría que las cubra un dedo. Cierra y cuece 20 min a presión a fuego medio-bajo. Deja que la presión baje sola, añade el azafrán, sala y reposa 10 min.')
t('estofado','ox',50,'Tras dorar la carne y hacer el sofrito con el vino, cubre con el caldo y cocina 20 min a presión. Abre, añade las patatas cascadas y 5 min más a presión.')
t('riojana','ox',25,'Haz el sofrito con el chorizo en la olla, añade las patatas cascadas y el agua justa y cocina 6 min a presión. Reposa 5 min antes de abrir.')
t('pepitoria','ox',35,'Dora el pollo y pocha la cebolla en la olla, añade vino y caldo y cocina 10 min a presión. Abre, añade el majado y cuece 3 min sin tapa.')
t('albondigas','ox',35,'Con la salsa ya triturada en la olla, añade las albóndigas doradas y cocina 5 min a presión.')
t('sopa-fideos','ox',25,'Pon el pollo y las verduras con el agua y cocina 10 min a presión. Cuela y cuece los fideos en el caldo.')
t('porrusalda','ox',20,'Tras rehogar el puerro, añade patata, zanahoria y caldo y cocina 8 min a presión.')
t('crema-calabacin','ox',18,'Rehoga el puerro, añade el resto con agua justa y cocina 6 min a presión. Tritura con los quesitos.')
t('crema-zanahoria','ox',18,'Rehoga la cebolla, añade el resto con el caldo y cocina 7 min a presión. Tritura con la leche de coco.')
t('minestrone','ox',28,'Haz el sofrito, añade verduras, tomate y caldo y cocina 6 min a presión. Abre y cuece la pasta con las alubias sin tapa.')
t('chili','ox',30,'Tras dorar la carne con las especias, añade tomate y alubias y cocina 10 min a presión.')
t('costillas','ox',45,'Cuece el costillar sazonado con 200 ml de agua 25 min a presión. Pincela con barbacoa y gratina 10 min en el horno o en la air fryer a 200 °C.')
t('costillas','af',60,'Tras cocerlas en la olla (o envueltas en papel en el horno), pincélalas con barbacoa y dóralas en la air fryer a 200 °C 8-10 min.')
t('pulled-pork','ox',80,'Cocina la carne sazonada con la cebolla y 200 ml de agua 60 min a presión. Desmenuza y mezcla con la barbacoa.')
t('cochinita','ox',70,'Tras marinar, cocina la carne con la marinada y 100 ml de agua 45 min a presión. Desmenuza y reduce el jugo si hace falta.')
t('ajiaco','ox',35,'Cocina el pollo con el caldo, las patatas y las mazorcas 12 min a presión. Desmenuza el pollo y añade las hierbas.')
t('pabellon','ox',50,'Cuece la falda con agua y sal 15 min a presión y desmenúzala mientras haces el resto.')
t('locro','ox',45,'Tras dorar carnes y cebolla, añade calabaza, maíz y caldo y cocina 20 min a presión. Abre, añade las alubias y cuece 5 min.')
t('feijoada','ox',55,'Dora las carnes, añade la cebolla y el ajo, cubre de agua y cocina 25 min a presión. Abre, añade los frijoles y cuece 15 min sin tapa.')
t('pho','ox',30,'Cocina el caldo con la cebolla tostada, el jengibre y las especias 15 min a presión.')
t('cocido','ox',120,'La receta ya está pensada para olla exprés. Sin olla, cuenta unas 3 horas a fuego lento.')
t('croquetas','af',85,'Pinta las croquetas empanadas con un poco de aceite y cocina a 200 °C 8-10 min, girándolas a mitad. Mejor bien frías de la nevera o congeladas.')
t('flamenquines','af',35,'Pulveriza con aceite y cocina a 190 °C 14 min girando a mitad. Las patatas también: 20 min a 200 °C con 1 cda de aceite.')
t('san-jacobos','af',22,'Pulveriza con aceite y cocina a 190 °C 10 min, dándoles la vuelta a mitad.')
t('filetes-rusos','af',30,'Haz las patatas en la air fryer a 200 °C 20 min con 1 cda de aceite mientras fríes los filetes (o hazlos también a 190 °C 10 min).')
t('pollo-asado','af',55,'Cocina los cuartos de pollo sazonados a 180 °C 35-40 min con la piel hacia arriba al final. Las patatas en gajos, 20 min a 200 °C.')
t('patatas-pobre','af',30,'Mezcla patata, cebolla y pimiento con 1 cda de aceite y sal y cocina a 180 °C 20 min removiendo dos veces. Añade el ajo los últimos 3 min.')
t('huevos-rotos','af',28,'Haz las patatas con 1 cda de aceite a 200 °C 18-20 min, agitando la cesta a mitad. Solo fríes los huevos.')
t('cachopo','af',35,'Pulveriza con aceite y cocina a 190 °C 12-14 min, girándolo a mitad. Si no cabe, hazlo de uno en uno.')
t('secreto','af',30,'Las patatas en gajos con 1 cda de aceite a 200 °C 20 min mientras haces el secreto a la plancha.')
t('hamburguesa','af',30,'Patatas en bastones con 1 cda de aceite a 200 °C 18-20 min, agitando dos veces.')
t('salmon-horno','af',25,'Verduras con aceite a 180 °C 12 min; añade el salmón encima y 8 min más.')
t('falafel','af',40,'Pinta los falafel con aceite y cocina a 190 °C 12 min, girándolos a mitad.')
t('pollo-limon','af',35,'Pollo y patatas con la marinada en la cesta a 190 °C 25 min, removiendo a mitad.')
t('pollo-frito','af',40,'Tras rebozar, pulveriza bien con aceite y cocina a 190 °C 20 min, girando a mitad hasta que esté dorado.')
t('katsu','af',30,'Pulveriza el pollo empanado con aceite y cocina a 200 °C 12 min, girándolo a mitad.')
t('parmesana','af',30,'Pechugas empanadas pulverizadas con aceite a 200 °C 8 min. Cubre con tomate y mozzarella y 4 min más.')
t('milanesa','af',30,'Milanesas pulverizadas con aceite a 200 °C 8-10 min. Añade tomate, jamón y mozzarella y 3 min más.')
t('samosas','af',45,'Pinta con mantequilla y cocina a 180 °C 10 min por tandas.')
t('rollitos','af',35,'Pinta con aceite y cocina a 190 °C 10 min, girando a mitad.')
t('empanadas','af',70,'Pinta con huevo y cocina a 180 °C 12 min por tandas.')
t('tandoori','af',35,'Cocina el pollo marinado a 200 °C 18 min, girando a mitad, hasta que tenga zonas tostadas.')
t('tikka','af',30,'Brochetas (cortas, para que quepan) a 200 °C 12 min, girando a mitad.')
t('patata-rellena','af',45,'Patatas pinchadas y untadas de aceite a 200 °C 35-40 min. Rellena y gratina 3 min más.')
t('buddha-bowl','af',25,'Garbanzos y boniato con aceite y pimentón a 200 °C 15 min, agitando a mitad.')
t('quinoa','af',22,'El boniato en dados con aceite a 200 °C 15 min mientras cuece la quinoa.')
t('nachos','af',15,'Monta los nachos en un recipiente apto y gratina a 180 °C 4-5 min.')
t('pimientos-rellenos','af',45,'Cocina los pimientos rellenos a 180 °C 20 min (pon las tapas los últimos 5 min).')
t('calabacin-relleno','af',35,'Barquitas con aceite a 180 °C 8 min; rellena, cubre de queso y 8 min más.')
t('crema-calabaza','af',35,'Asa calabaza, cebolla y zanahoria en la air fryer a 200 °C 18 min en lugar del horno.')
t('hamburguesa-alubias','af',30,'Pulveriza con aceite y cocina a 190 °C 12 min, girando con cuidado a mitad.')

# Ampliación del recetario
t('caldo-gallego','ox',30,'Cuece el hueso, la panceta y el chorizo con el agua 10 min a presión. Abre, añade patata y repollo y 4 min más a presión; después las alubias, 3 min sin tapa.')
t('carrillada','ox',55,'Tras dorar la carne y hacer el sofrito con el vino, cubre con el caldo justo y cocina 35 min a presión. Deja bajar la presión sola.')
t('magro-tomate','ox',30,'Dora la carne, haz el sofrito con el tomate en la olla y cocina 12 min a presión.')
t('ropa-vieja','ox',35,'Cuece la ternera y el pollo cubiertos de agua con sal 15 min a presión y desmenúzalos.')
t('ropa-vieja','af',60,'Fríe las patatas en dados en la air fryer a 200 °C 18 min con 1 cda de aceite, agitando a mitad.')
t('olla-gitana','ox',25,'Con el sofrito hecho, añade caldo, patata, judías, calabaza, pera y azafrán y cocina 4 min a presión. Abre y añade garbanzos y majado, 3 min sin tapa.')
t('chilindron','ox',35,'Dora el pollo, haz el sofrito con jamón y vino, añade el tomate y cocina 10 min a presión.')
t('pincho-moruno','af',35,'Haz las brochetas en la air fryer a 200 °C 10-12 min, girándolas a mitad. Las patatas y pimientos, antes, 18 min a 200 °C.')
t('chuletas-mojo','ox',25,'Cuece las patatas con poca agua y mucha sal 6 min a presión. Escurre y arrúgalas en el cazo al fuego.')
t('tajin','ox',35,'Tras dorar el pollo y pochar la cebolla con las especias, añade el caldo y cocina 10 min a presión. Abre, añade ciruelas y miel y reduce 5 min.')
t('shawarma','af',40,'Haz los contramuslos marinados en la air fryer a 200 °C 14 min, girándolos a mitad. Las patatas, antes, 18 min.')
t('cacciatora','ox',35,'Dora el pollo, haz el sofrito con el vino y el tomate y cocina 12 min a presión.')
t('pollo-limon-chino','af',35,'Pulveriza el pollo rebozado con aceite y hazlo en la air fryer a 200 °C 12 min, agitando a mitad.')
t('pollo-coreano','af',40,'Pulveriza el pollo rebozado con aceite y hazlo en la air fryer a 200 °C 16 min, agitando dos veces.')
t('char-siu','af',45,'Asa las tiras de lomo marinadas en la air fryer a 190 °C 18 min, pincelando y girando a mitad.')
t('khao-man-gai','ox',35,'Cuece el pollo con el agua, el jengibre, el ajo y sal 10 min a presión.')
t('chicken-65','af',38,'Pulveriza el pollo con aceite y hazlo en la air fryer a 200 °C 15 min, agitando a mitad.')
t('seekh-kebab','af',33,'Haz los kebabs en la air fryer a 200 °C 10 min, girándolos a mitad.')
t('meatloaf','af',45,'Haz el pastel de carne en la air fryer a 180 °C 30 min, en un molde que quepa en la cesta.')
t('alitas','af',35,'Haz las alitas en la air fryer a 200 °C 22 min, agitando a mitad. Las patatas, en otra tanda, 18 min.')
t('sopa-patata-bacon','ox',22,'Tras dorar el bacon y pochar la cebolla, añade patatas y caldo y cocina 6 min a presión.')
t('pollo-bbq','af',40,'Haz los muslos en la air fryer a 190 °C 22 min, pincela con barbacoa y 5 min más.')
t('carnitas','ox',65,'Cocina la carne con el zumo, las especias y agua justa 40 min a presión. Abre y deja evaporar el líquido para dorarla.')
t('flautas','af',35,'Pinta las flautas con aceite y hazlas en la air fryer a 200 °C 10 min, girándolas a mitad.')
t('molletes','af',18,'Gratina los molletes en la air fryer a 200 °C 5-6 min.')
t('pollo-brasa','af',55,'Asa el pollo marinado en la air fryer a 190 °C 30 min, con la piel hacia arriba los últimos 10. Las patatas, después, 18 min a 200 °C.')
t('chivito','af',28,'Haz las patatas en bastones en la air fryer a 200 °C 18 min con 1 cda de aceite.')
t('arroz-pollo-peruano','ox',35,'Dora el pollo y haz el sofrito de cilantro en la olla. Añade arroz, verduras y 400 ml de caldo y cocina 6 min a presión; reposa 5 min.')
t('empanadillas-espinacas','af',30,'Hazlas en la air fryer a 190 °C 10 min, pintadas con huevo.')
t('gratin-patata','ox',35,'Cuece las rodajas de patata en la nata con la leche 3 min a presión. Pásalas a una fuente, cubre con queso y gratina 10 min.')
