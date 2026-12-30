# Recetas base para 2 personas. Formato:
# (id, nombre, cocina, base, minutos, dificultad 1-3, coste 1-3, etiquetas, momento, (kcal, prot, hc, grasa) por ración, ingredientes, pasos)
# etiquetas: v=vegetariana, p=pescado/marisco ; momento: c=comida, n=cena
R = []
def r(*a): R.append(a)

# ---------------- ESPAÑOLA TRADICIONAL ----------------
r("cocido","Cocido madrileño","Española","legumbre",120,2,2,"","c",(820,55,62,38),
"""200 g garbanzos secos
300 g morcillo de ternera
1 muslo de pollo
100 g tocino
1 chorizo
1 morcilla
1 hueso de jamón
2 zanahoria
2 patata
60 g fideos finos
sal""",
"""La noche anterior pon los garbanzos en remojo con agua templada y una pizca de sal.|0
Pon en la olla exprés el morcillo, el pollo, el tocino y el hueso con 2,5 l de agua fría. Lleva a ebullición y retira la espuma que suba.|15
Añade los garbanzos escurridos dentro de una malla, las zanahorias peladas, el chorizo y la morcilla. Cierra la olla y cuece 35 min desde que suba la válvula.|45
Deja salir el vapor, abre, añade las patatas peladas en trozos grandes y cuece 15 min más sin presión.|20
Cuela el caldo a otra cazuela, llévalo a ebullición y cuece los fideos el tiempo del paquete. Sirve primero la sopa.|10
Sirve después los garbanzos con las verduras y, en otra fuente, las carnes troceadas.|5""")

r("fabada","Fabada asturiana","Española","legumbre",150,2,2,"f","c",(760,42,58,40),
"""250 g fabes
1 chorizo asturiano
1 morcilla asturiana
100 g panceta
1 hebra azafrán
sal""",
"""Deja las fabes en remojo en agua fría unas 12 horas.|0
Escúrrelas y ponlas en una cazuela amplia con el chorizo, la morcilla y la panceta enteros. Cubre con agua fría dos dedos por encima.|5
Lleva a ebullición a fuego medio-alto y retira la espuma. Baja el fuego al mínimo.|10
Cuece tapado muy suave unas 2 horas. Cada 20-30 min «asusta» las fabes con un chorrito de agua fría y mueve la cazuela en vaivén (sin remover con cuchara para no romperlas).|120
A mitad de cocción añade el azafrán tostado y desmenuzado. Prueba y sala al final.|5
Saca el compango, trocéalo y vuelve a ponerlo. Deja reposar 10 min antes de servir.|10""")

r("potaje","Potaje de garbanzos con espinacas","Española","legumbre",40,1,1,"v","c",(480,22,62,15),
"""400 g garbanzos cocidos
200 g espinacas frescas
1 cebolla
2 diente ajo
1 tomate
1 cdta pimentón dulce
1 hoja laurel
2 huevo
500 ml caldo de verduras
aceite de oliva
sal""",
"""Cuece los huevos 10 min en agua hirviendo, enfríalos y pélalos.|10
Pica la cebolla y los ajos. Sofríe en una cazuela con 3 cdas de aceite a fuego medio 8 min.|8
Añade el tomate rallado y cocina 5 min hasta que pierda el agua. Retira del fuego, agrega el pimentón y remueve rápido.|6
Incorpora los garbanzos escurridos, el laurel y el caldo. Cuece a fuego suave 10 min.|10
Añade las espinacas lavadas, deja que se ablanden 3 min y rectifica de sal. Sirve con el huevo duro troceado por encima.|4""")

r("judias-chorizo","Alubias blancas estofadas con chorizo","Española","legumbre",40,1,1,"","c",(610,30,55,28),
"""400 g alubias blancas cocidas
1 chorizo
1 cebolla
1 pimiento verde
1 zanahoria
2 diente ajo
1 cdta pimentón dulce
1 hoja laurel
400 ml caldo de pollo
aceite de oliva
sal""",
"""Pica la cebolla, el pimiento, la zanahoria y los ajos en daditos.|8
Sofríe las verduras con 2 cdas de aceite a fuego medio 10 min.|10
Añade el chorizo en rodajas y rehoga 3 min para que suelte la grasa. Agrega el pimentón y remueve.|3
Incorpora las alubias escurridas y enjuagadas, el laurel y el caldo. Cuece suave 15 min.|15
Aplasta unas cuantas alubias contra la pared de la cazuela para espesar el caldo. Sala y sirve.|2""")

r("riojana","Patatas a la riojana","Española","cerdo",45,1,1,"","c",(560,20,55,28),
"""4 patata
1 chorizo
1 cebolla
1 pimiento verde
2 diente ajo
1 cdta pimentón dulce
1 ñora
1 hoja laurel
aceite de oliva
sal""",
"""Hidrata la ñora en agua caliente 15 min y raspa su carne con un cuchillo.|5
Pica cebolla, pimiento y ajo. Pocha en una cazuela con 3 cdas de aceite 8 min a fuego medio.|8
Añade el chorizo en rodajas gruesas y rehoga 3 min. Incorpora el pimentón y la carne de ñora.|3
Pela las patatas y «cáscalas» (corta a medias y rompe) para que suelten almidón. Añádelas y remueve.|5
Cubre con agua justa, añade el laurel y sal. Cuece 20-25 min a fuego medio hasta que la patata esté tierna y el caldo trabado.|25""")

r("pepitoria","Pollo en pepitoria","Española","pollo",60,2,2,"","c",(590,42,14,40),
"""600 g contramuslos de pollo
1 cebolla
2 diente ajo
40 g almendras crudas
2 huevo
100 ml vino blanco
300 ml caldo de pollo
1 hebra azafrán
1 hoja laurel
harina
aceite de oliva
sal""",
"""Cuece los huevos 10 min, pela y separa yemas y claras.|10
Salpimienta el pollo, pásalo por harina y dóralo en una cazuela con aceite. Reserva.|10
En el mismo aceite fríe los ajos y las almendras hasta que estén dorados. Sácalos al mortero.|3
Pocha la cebolla picada en la cazuela 8 min. Devuelve el pollo, añade el vino y deja evaporar 2 min.|10
Cubre con el caldo, añade el laurel y cuece tapado 25 min.|25
Machaca en el mortero ajos, almendras, azafrán y yemas con un poco de caldo. Añade a la cazuela, cuece 3 min más y sirve con la clara picada.|5""")

r("pollo-ajillo","Pollo al ajillo","Española","pollo",35,1,1,"","cn",(520,45,4,35),
"""700 g pollo troceado
1 cabeza ajo
100 ml vino blanco
1 hoja laurel
1 guindilla
perejil
aceite de oliva
sal""",
"""Salpimienta el pollo. Separa los dientes de ajo y aplástalos ligeramente sin pelar.|5
Calienta 5 cdas de aceite en una sartén amplia y dora el pollo a fuego medio-alto por todos los lados, unos 12 min.|12
Baja el fuego, añade los ajos, el laurel y la guindilla y cocina 5 min removiendo para que no se quemen.|5
Vierte el vino, tapa y cocina a fuego suave 10 min hasta que el pollo esté hecho y la salsa reducida.|10
Espolvorea perejil picado y sirve. Queda genial con patatas fritas o ensalada.|3""")

r("albondigas","Albóndigas en salsa","Española","ternera",50,2,1,"","c",(610,35,30,38),
"""400 g carne picada mixta
1 huevo
1 rebanada pan
50 ml leche
2 diente ajo
1 cebolla
1 zanahoria
100 ml vino blanco
300 ml caldo de carne
perejil
harina
aceite de oliva
sal""",
"""Remoja el pan en la leche. Mezcla la carne con el huevo, el pan escurrido, 1 ajo picado, perejil y sal.|8
Forma bolas del tamaño de una nuez, pásalas por harina y dóralas en aceite. Reserva.|12
En el mismo aceite pocha la cebolla, el otro ajo y la zanahoria picados 10 min.|10
Añade el vino y deja reducir 2 min. Agrega el caldo, cuece 5 min y tritura la salsa.|8
Devuelve las albóndigas a la salsa y cuece tapado a fuego suave 12 min. Sirve con arroz blanco o patatas.|12""")

r("estofado","Estofado de ternera con patatas","Española","ternera",90,1,2,"","c",(640,42,45,30),
"""500 g ternera para guisar
3 patata
2 zanahoria
1 cebolla
2 diente ajo
1 tomate
150 ml vino tinto
1 hoja laurel
500 ml caldo de carne
harina
aceite de oliva
sal""",
"""Corta la carne en dados, salpimienta y enharina ligeramente. Dórala en tandas en una olla con aceite. Reserva.|12
Sofríe cebolla, ajo y zanahoria en rodajas 8 min. Añade el tomate rallado y cocina 5 min.|13
Devuelve la carne, vierte el vino y deja reducir 3 min. Cubre con el caldo y añade el laurel.|5
Cuece tapado a fuego suave 45 min (o 20 min en olla exprés).|45
Añade las patatas cascadas, cubre con agua si hace falta y cuece 15 min más hasta que estén tiernas.|15""")

r("tortilla","Tortilla de patatas","Española","huevo",35,2,1,"v","cn",(520,18,38,32),
"""4 patata
1 cebolla
5 huevo
aceite de oliva
sal""",
"""Pela las patatas, córtalas en láminas finas y pica la cebolla en juliana.|8
Confita patata y cebolla en abundante aceite a fuego medio-bajo 15-18 min hasta que estén tiernas. Escurre bien.|18
Bate los huevos con sal, añade la patata y deja reposar 5 min.|5
Calienta 1 cda de aceite en una sartén de 20 cm, vierte la mezcla y cuaja 3 min a fuego medio.|3
Dale la vuelta con un plato y cuaja 1-2 min por el otro lado. Mejor jugosa por dentro.|2""")

r("pisto","Pisto manchego con huevo","Española","verdura",45,1,1,"v","cn",(330,13,24,21),
"""2 calabacín
1 pimiento rojo
1 pimiento verde
1 cebolla
400 g tomate triturado
2 huevo
1 cdta azúcar
aceite de oliva
sal""",
"""Pica la cebolla y los pimientos en dados de 1 cm. Corta el calabacín en dados similares.|8
Pocha la cebolla en 3 cdas de aceite 5 min. Añade los pimientos y cocina 10 min a fuego medio.|15
Incorpora el calabacín, sala y cocina 8 min más.|8
Añade el tomate y el azúcar y deja reducir 10 min hasta que quede meloso.|10
Sirve con un huevo frito encima de cada ración.|4""")

r("salmorejo","Salmorejo con huevo y jamón","Española","verdura",20,1,1,"","cn",(420,15,32,26),
"""600 g tomate pera
100 g pan del día anterior
1 diente ajo
60 ml aceite de oliva
1 huevo
50 g jamón serrano
sal""",
"""Cuece el huevo 10 min, enfría y pica.|10
Lava y trocea los tomates. Tritúralos con el ajo hasta obtener un puré fino.|4
Añade el pan troceado, deja que se empape 5 min y vuelve a triturar.|5
Con la batidora en marcha añade el aceite en hilo y la sal hasta que emulsione. Enfría en la nevera.|3
Sirve con el huevo picado, el jamón en tiras y un hilo de aceite.|2""")

r("gazpacho","Gazpacho andaluz","Española","verdura",15,1,1,"v","cn",(220,4,18,15),
"""700 g tomate maduro
1 pepino
1/2 pimiento verde
1 diente ajo
40 g pan del día anterior
30 ml aceite de oliva
1 cda vinagre
sal""",
"""Lava y trocea tomates, pepino pelado y pimiento.|5
Tritura todas las verduras con el ajo, el pan, el vinagre y la sal.|4
Añade el aceite poco a poco mientras sigues triturando. Pasa por un colador si lo quieres fino.|3
Enfría al menos 1 hora y sirve con picatostes o verduras picadas.|3""")

r("cubana","Arroz a la cubana","Española","arroz",25,1,1,"v","cn",(640,17,95,22),
"""160 g arroz redondo
2 huevo
2 plátano
300 g tomate frito
1 diente ajo
aceite de oliva
sal""",
"""Dora el ajo en una cazuela con 1 cda de aceite, añade el arroz, rehoga 1 min y cubre con 400 ml de agua y sal.|3
Cuece 17 min a fuego medio-bajo y deja reposar tapado.|17
Calienta el tomate frito en un cazo.|3
Fríe los plátanos partidos a lo largo y después los huevos en abundante aceite.|6
Moldea el arroz con un cuenco y sirve con el tomate, el huevo y el plátano.|2""")

r("macarrones-chorizo","Macarrones con chorizo","Española","pasta",30,1,1,"","c",(690,26,85,26),
"""200 g macarrones
1 chorizo
1 cebolla
400 g tomate triturado
50 g queso rallado
1 cdta orégano
aceite de oliva
sal""",
"""Cuece los macarrones en agua con sal el tiempo del paquete y escurre.|11
Mientras, pocha la cebolla picada con 2 cdas de aceite 8 min.|8
Añade el chorizo en daditos y rehoga 3 min. Incorpora el tomate, el orégano y cocina 10 min.|13
Mezcla la pasta con la salsa. Si quieres, ponla en una fuente con el queso y gratina 5 min.|6""")

r("huevos-rotos","Huevos rotos con jamón","Española","huevo",30,1,1,"","n",(620,24,45,38),
"""4 patata
4 huevo
80 g jamón serrano
aceite de oliva
sal""",
"""Pela y corta las patatas en bastones o rodajas finas.|5
Fríelas en abundante aceite a fuego medio 12 min y sube el fuego al final para dorarlas. Escurre y sala.|15
Fríe los huevos con la yema líquida.|5
Pon las patatas en un plato, los huevos encima y el jamón. Rompe los huevos con el tenedor al servir.|2""")

r("sopa-ajo","Sopa castellana de ajo","Española","sopa",25,1,1,"","n",(340,16,32,16),
"""4 diente ajo
100 g pan del día anterior
50 g jamón serrano
2 huevo
1 cdta pimentón dulce
800 ml caldo de pollo
aceite de oliva
sal""",
"""Lamina los ajos y dóralos suavemente en una cazuela con 3 cdas de aceite.|4
Añade el jamón en taquitos y el pan en rebanadas finas. Rehoga 2 min.|3
Retira del fuego, añade el pimentón y vierte el caldo enseguida.|2
Cuece 10 min a fuego suave. Casca los huevos encima y cuaja 3 min tapado.|13""")

r("sopa-fideos","Sopa de fideos con pollo","Española","sopa",40,1,1,"","n",(320,24,30,10),
"""1 muslo de pollo
1 zanahoria
1 puerro
1 rama apio
60 g fideos finos
1 huevo
sal""",
"""Pon el pollo, la zanahoria, el puerro y el apio en una olla con 1,2 l de agua y sal.|5
Cuece 30 min a fuego suave retirando la espuma (o 10 min en olla exprés).|30
Cuela el caldo, desmenuza el pollo y pica la zanahoria.|5
Vuelve a hervir el caldo, cuece los fideos 3-4 min y añade el pollo, la zanahoria y huevo duro picado si quieres.|5""")

r("croquetas","Croquetas caseras de jamón","Española","cerdo",90,3,1,"","n",(540,18,40,34),
"""100 g jamón serrano
1/2 cebolla
60 g mantequilla
60 g harina
600 ml leche entera
2 huevo
100 g pan rallado
nuez moscada
aceite de girasol
sal""",
"""Pica muy fino la cebolla y el jamón. Pocha la cebolla en la mantequilla 6 min a fuego suave.|6
Añade el jamón y la harina y tuesta 3 min removiendo.|3
Agrega la leche caliente poco a poco sin dejar de remover. Cocina 15 min hasta que la masa se despegue. Añade nuez moscada.|15
Pasa a una fuente, tapa a piel con film y enfría al menos 2 h (mejor de un día para otro).|5
Forma las croquetas, pásalas por huevo batido y pan rallado.|25
Fríe en aceite bien caliente por tandas 2 min y escurre en papel. Se pueden congelar antes de freír.|15""")

r("lomo-pimientos","Lomo con pimientos","Española","cerdo",25,1,1,"","cn",(450,36,10,30),
"""400 g lomo de cerdo en filetes
2 pimiento verde
1 pimiento rojo
2 diente ajo
aceite de oliva
sal""",
"""Corta los pimientos en tiras y lamina los ajos.|5
Fríe los pimientos a fuego medio con 3 cdas de aceite 12 min hasta que estén tiernos. Añade el ajo al final. Reserva.|12
Salpimienta el lomo y hazlo a la plancha muy caliente 1-2 min por lado.|5
Sirve el lomo con los pimientos por encima.|2""")

r("merluza-verde","Merluza en salsa verde","Española","pescado",30,2,2,"p","cn",(330,34,8,17),
"""400 g merluza en lomos
3 diente ajo
1 cda harina
100 ml vino blanco
200 ml caldo de pescado
50 g guisantes
perejil
aceite de oliva
sal""",
"""Sala la merluza y deja a temperatura ambiente 10 min.|10
En una cazuela baja, dora suavemente los ajos picados en 4 cdas de aceite.|3
Añade la harina, rehoga 1 min y vierte el vino. Deja reducir 2 min.|3
Añade el caldo poco a poco, los guisantes y abundante perejil picado.|3
Coloca la merluza con la piel hacia arriba y cocina 4-5 min moviendo la cazuela en vaivén. Da la vuelta y 2 min más.|7""")

r("merluza-romana","Merluza a la romana con ensalada","Española","pescado",20,1,2,"p","cn",(390,30,20,21),
"""400 g merluza en lomos
2 huevo
harina
1 limón
1 lechuga
1 tomate
aceite de girasol
sal""",
"""Corta la merluza en trozos, sécala y sálala.|4
Pasa cada trozo por harina y después por huevo batido.|4
Fríe en aceite caliente 2 min por cada lado hasta que dore. Escurre en papel.|7
Sirve con la ensalada de lechuga y tomate aliñada y unas cuñas de limón.|5""")

r("arroz-pollo","Arroz caldoso con pollo","Española","arroz",45,1,1,"","c",(610,35,72,19),
"""400 g contramuslos de pollo
160 g arroz redondo
1 pimiento rojo
1 cebolla
2 diente ajo
1 tomate
1 cdta pimentón dulce
1 hebra azafrán
900 ml caldo de pollo
aceite de oliva
sal""",
"""Trocea el pollo, salpimienta y dóralo en una cazuela con aceite 8 min. Reserva.|8
Sofríe cebolla, pimiento y ajo picados 8 min. Añade el tomate rallado y cocina 4 min.|12
Devuelve el pollo, añade el pimentón y enseguida el caldo caliente con el azafrán. Cuece 5 min.|6
Incorpora el arroz y cuece 17 min a fuego medio removiendo de vez en cuando.|17
Deja reposar 2 min y sirve al momento, caldoso.|2""")

r("paella","Paella de pollo y verduras","Española","arroz",60,2,2,"f","c",(650,36,78,21),
"""400 g pollo troceado
160 g arroz bomba
100 g judías verdes planas
1 tomate
1 pimiento rojo
1 cdta pimentón dulce
1 hebra azafrán
1 rama romero
700 ml caldo de pollo
aceite de oliva
sal""",
"""Calienta 4 cdas de aceite en la paella y dora el pollo salado a fuego medio 12 min.|12
Añade las judías troceadas y el pimiento en tiras y rehoga 5 min.|5
Haz un hueco en el centro, añade el tomate rallado y sofríe 4 min. Agrega el pimentón.|5
Vierte el caldo caliente con el azafrán y el romero. Cuando hierva, reparte el arroz en forma de cruz y extiéndelo.|5
Cuece 10 min a fuego fuerte y 8 min a fuego suave sin remover. Sube 1 min al final para el socarrat.|19
Retira, tapa con un paño y deja reposar 5 min.|5""")

r("garbanzos-chorizo","Garbanzos con chorizo y pimentón","Española","legumbre",30,1,1,"","c",(620,30,52,32),
"""400 g garbanzos cocidos
1 chorizo
1 cebolla
2 diente ajo
1 pimiento rojo
1 cdta pimentón de la Vera
300 ml caldo de pollo
aceite de oliva
sal""",
"""Pica la cebolla, el pimiento y los ajos. Sofríe con 2 cdas de aceite 8 min.|8
Añade el chorizo en rodajas y rehoga 3 min.|3
Incorpora el pimentón, los garbanzos escurridos y el caldo.|2
Cuece 12 min a fuego medio hasta que espese y sirve con pan.|12""")

r("pimientos-rellenos","Pimientos rellenos de carne","Española","ternera",60,2,1,"","c",(560,32,30,34),
"""4 pimiento rojo
300 g carne picada mixta
1 cebolla
50 g arroz redondo
200 g tomate frito
50 g queso rallado
aceite de oliva
sal""",
"""Precalienta el horno a 190 °C. Corta la tapa de los pimientos y vacíalos.|5
Cuece el arroz 10 min en agua con sal y escúrrelo.|10
Pocha la cebolla picada 6 min, añade la carne y dórala 6 min. Mezcla con el arroz y la mitad del tomate.|12
Rellena los pimientos, cubre con el resto del tomate y el queso. Pon las tapas al lado.|5
Hornea 30 min hasta que los pimientos estén tiernos.|30""")

r("calabacin-relleno","Calabacines rellenos gratinados","Española","ternera",45,2,1,"","cn",(450,26,16,31),
"""2 calabacín
250 g carne picada mixta
1 cebolla
150 g tomate frito
60 g queso rallado
aceite de oliva
sal""",
"""Precalienta el horno a 200 °C. Parte los calabacines a lo largo y vacíalos dejando 1 cm de pared. Pica la pulpa.|8
Hornea las barquitas 10 min con un poco de aceite y sal.|10
Pocha la cebolla 5 min, añade la carne y la pulpa y cocina 8 min. Agrega el tomate.|13
Rellena las barquitas, cubre con queso y gratina 12 min.|14""")

r("judias-verdes","Judías verdes con patata y huevo","Española","verdura",30,1,1,"v","cn",(330,13,32,17),
"""400 g judías verdes
2 patata
2 huevo
2 diente ajo
1 cdta pimentón dulce
aceite de oliva
sal""",
"""Cuece los huevos 10 min, enfría y pela.|10
Cuece las judías troceadas y las patatas en dados en agua con sal 15 min. Escurre.|15
Dora el ajo laminado en 3 cdas de aceite, retira del fuego y añade el pimentón.|3
Riega las judías y patatas con el refrito y sirve con el huevo en cuartos.|2""")

r("crema-calabacin","Crema de calabacín y quesitos","Española","sopa",30,1,1,"v","n",(260,8,18,17),
"""3 calabacín
1 puerro
1 patata
4 quesito
aceite de oliva
sal""",
"""Lava y trocea el calabacín con piel, el puerro y la patata.|5
Rehoga el puerro en 2 cdas de aceite 4 min. Añade calabacín y patata y rehoga 3 min.|7
Cubre justo con agua, sala y cuece 15 min.|15
Retira parte del agua si está muy líquida, añade los quesitos y tritura hasta que quede fina.|3""")

r("crema-calabaza","Crema de calabaza asada","Mediterránea","sopa",40,1,1,"v","n",(240,6,30,11),
"""700 g calabaza
1 cebolla
1 zanahoria
1 diente ajo
50 ml nata para cocinar
500 ml caldo de verduras
nuez moscada
aceite de oliva
sal""",
"""Precalienta el horno a 200 °C. Corta calabaza, cebolla y zanahoria en trozos, riega con aceite y sal y asa 25 min.|28
Pasa las verduras asadas a una cazuela con el ajo y el caldo y cuece 5 min.|5
Tritura con la nata y una pizca de nuez moscada. Ajusta de sal.|4
Sirve con unas pipas de calabaza o picatostes.|2""")

r("revuelto-trigueros","Revuelto de trigueros y jamón","Española","huevo",20,1,2,"","n",(380,24,6,29),
"""1 manojo espárragos trigueros
4 huevo
60 g jamón serrano
1 diente ajo
aceite de oliva
sal""",
"""Corta la parte dura de los espárragos y trocea el resto.|4
Saltéalos con 2 cdas de aceite y el ajo picado 6 min. Añade el jamón 1 min.|7
Bate los huevos con sal, viértelos y remueve a fuego suave hasta que cuajen jugosos.|4""")

r("migas","Migas con chorizo y uvas","Española","cerdo",40,2,1,"f","c",(690,22,62,40),
"""300 g pan del día anterior
1 chorizo
100 g panceta
4 diente ajo
1 pimiento verde
150 g uvas
1 cdta pimentón dulce
aceite de oliva
sal""",
"""La víspera corta el pan en dados pequeños, humedécelo con agua con sal y tápalo con un paño.|10
En una sartén grande fríe los ajos con piel, la panceta y el chorizo en trozos. Saca y reserva.|8
Fríe el pimiento en tiras y reserva.|5
En la misma grasa añade el pan y remueve sin parar a fuego medio 15 min hasta que quede suelto y dorado.|15
Incorpora el pimentón, el embutido y el pimiento. Sirve con uvas.|3""")

r("flamenquines","Flamenquines con patatas","Española","cerdo",35,2,1,"","n",(720,38,48,40),
"""4 filete lomo de cerdo
4 loncha jamón serrano
4 loncha queso
1 huevo
80 g pan rallado
2 patata
harina
aceite de girasol
sal""",
"""Aplana los filetes, pon encima jamón y queso y enróllalos apretando.|8
Pásalos por harina, huevo y pan rallado.|5
Corta las patatas en bastones y fríelas. Reserva.|12
Fríe los flamenquines en aceite caliente 5 min, girándolos, hasta que estén dorados.|8""")

r("san-jacobos","San Jacobos caseros con ensalada","Española","cerdo",25,1,1,"","n",(560,32,30,34),
"""4 filete lomo de cerdo
2 loncha jamón york
2 loncha queso
1 huevo
80 g pan rallado
1 lechuga
1 tomate
aceite de girasol
sal""",
"""Haz bocadillos: filete, jamón york, queso y otro filete. Presiona los bordes.|5
Pasa por huevo batido y pan rallado.|4
Fríe en aceite caliente 3 min por lado y escurre.|8
Sirve con ensalada de lechuga y tomate.|5""")

r("filetes-rusos","Filetes rusos con tomate","Española","ternera",35,1,1,"","cn",(560,32,28,35),
"""400 g carne picada mixta
1 huevo
1 diente ajo
perejil
80 g pan rallado
300 g tomate frito
2 patata
aceite de girasol
sal""",
"""Mezcla la carne con el huevo, el ajo y el perejil picados, 2 cdas de pan rallado y sal.|5
Forma 4-6 filetes planos y pásalos por pan rallado.|5
Fríe las patatas en bastones o dados.|12
Fríe los filetes 3 min por lado. Sirve con el tomate frito caliente y las patatas.|10""")

r("pollo-asado","Pollo asado con patatas al horno","Española","pollo",75,1,1,"f","c",(610,45,38,30),
"""2 cuarto trasero de pollo
3 patata
1 cebolla
1 limón
3 diente ajo
100 ml vino blanco
1 rama romero
aceite de oliva
sal""",
"""Precalienta el horno a 200 °C. Corta las patatas en rodajas de 1 cm y la cebolla en juliana y ponlas en la bandeja con aceite y sal.|8
Coloca encima el pollo salpimentado, el limón en rodajas, los ajos y el romero. Riega con el vino.|5
Hornea 30 min, da la vuelta al pollo y hornea 25 min más hasta que la piel quede crujiente.|55
Deja reposar 5 min y sirve con el jugo de la bandeja.|5""")

r("secreto","Secreto ibérico con patatas y pimientos","Española","cerdo",30,1,2,"","cn",(720,32,35,50),
"""400 g secreto ibérico
2 patata
4 pimiento de Padrón
1 limón
sal en escamas
aceite de oliva""",
"""Corta las patatas en gajos y fríelas o hazlas en freidora de aire 20 min a 200 °C.|20
Saltea los pimientos de Padrón en una sartén con aceite 4 min y sálalos.|4
Haz el secreto a la plancha muy caliente 3-4 min por lado. Córtalo en tiras.|8
Sirve con sal en escamas y unas gotas de limón.|2""")

r("porrusalda","Porrusalda de puerro y patata","Española","sopa",40,1,1,"v","cn",(300,6,46,11),
"""4 puerro
3 patata
1 zanahoria
2 diente ajo
1 l caldo de verduras
aceite de oliva
sal""",
"""Limpia los puerros y córtalos en rodajas. Pela las patatas y la zanahoria y trocéalas.|8
Rehoga el ajo y el puerro en 3 cdas de aceite 6 min.|6
Añade patata y zanahoria, cubre con el caldo y cuece 25 min a fuego suave.|25
Aplasta un poco de patata para espesar y sirve caliente.|1""")

r("ensaladilla","Ensaladilla rusa casera","Española","verdura",40,1,1,"v","cn",(470,11,30,34),
"""3 patata
1 zanahoria
80 g guisantes congelados
2 huevo
50 g aceitunas sin hueso
1 pimiento asado
150 g mayonesa
sal""",
"""Cuece las patatas con piel y la zanahoria 25 min. Los últimos 10 min añade los huevos y los últimos 4 los guisantes.|25
Enfría, pela y corta todo en daditos.|8
Mezcla con las aceitunas en rodajas y la mayonesa. Ajusta de sal.|4
Decora con tiras de pimiento asado y sirve fría.|3""")

r("patatas-pobre","Patatas a lo pobre con huevo frito","Española","huevo",35,1,1,"v","n",(560,15,48,34),
"""4 patata
1 cebolla
1 pimiento verde
2 huevo
2 diente ajo
aceite de oliva
sal""",
"""Corta las patatas en rodajas finas, la cebolla y el pimiento en tiras.|8
Confita todo en abundante aceite a fuego medio 20 min. Añade el ajo los últimos minutos.|20
Escurre el aceite, sala y sirve con un huevo frito encima.|5""")

r("cachopo","Cachopo asturiano","Española","ternera",40,2,2,"f","c",(890,52,45,55),
"""2 filete ternera
4 loncha jamón serrano
4 loncha queso
2 huevo
100 g pan rallado
2 patata
harina
aceite de girasol
sal""",
"""Aplana los filetes. Sobre uno pon jamón y queso y cubre con otro filete. Haz dos cachopos.|8
Pásalos por harina, huevo batido y pan rallado, presionando bien.|6
Corta las patatas y fríelas. Reserva.|12
Fríe los cachopos en abundante aceite 3-4 min por lado. Escurre y sirve con patatas y pimientos si quieres.|10""")

r("arroz-horno","Arroz al horno","Española","arroz",50,2,1,"f","c",(720,32,78,30),
"""300 g costilla de cerdo
1 morcilla de cebolla
160 g arroz redondo
200 g garbanzos cocidos
1 tomate
1 patata
1 cabeza ajo
1 cdta pimentón dulce
500 ml caldo de cocido
aceite de oliva
sal""",
"""Precalienta el horno a 220 °C. Dora la costilla troceada, la morcilla en rodajas, la patata en rodajas y el tomate partido en una cazuela de barro con aceite. Reserva.|15
En la misma grasa sofríe el arroz 1 min con el pimentón y añade los garbanzos.|3
Distribuye todo en la cazuela de barro con la cabeza de ajo en el centro y vierte el caldo hirviendo.|5
Hornea 20 min y deja reposar 5 min antes de servir.|25""")

r("huevos-flamenca","Huevos a la flamenca","Española","huevo",30,1,1,"","cn",(450,22,25,29),
"""4 huevo
400 g tomate triturado
1 cebolla
80 g guisantes congelados
1 chorizo
1 pimiento asado
aceite de oliva
sal""",
"""Precalienta el horno a 200 °C. Pocha la cebolla picada 6 min y añade el chorizo en dados 2 min.|8
Incorpora el tomate y los guisantes y cocina 10 min.|10
Reparte la salsa en dos cazuelitas, casca 2 huevos en cada una y pon tiras de pimiento.|3
Hornea 8 min hasta que la clara cuaje y la yema siga líquida.|8""")

# ---------------- MEDITERRÁNEA ----------------
r("griega","Ensalada griega con pan de pita","Mediterránea","verdura",15,1,1,"v","n",(430,13,32,28),
"""2 tomate
1 pepino
1/2 cebolla morada
1/2 pimiento verde
100 g queso feta
50 g aceitunas negras
2 pan de pita
1 cdta orégano
aceite de oliva
sal""",
"""Corta el tomate en gajos, el pepino en medias lunas, la cebolla en juliana fina y el pimiento en aros.|7
Mezcla en una fuente con las aceitunas y pon el feta en bloque encima.|2
Aliña con aceite, sal y orégano.|1
Tuesta los panes de pita en la sartén y sirve.|4""")

r("pastitsio","Pastitsio griego (macarrones gratinados)","Mediterránea","pasta",75,2,1,"f","c",(780,38,70,38),
"""200 g macarrones
300 g carne picada de ternera
1 cebolla
200 g tomate triturado
1/2 cdta canela
40 g mantequilla
40 g harina
500 ml leche
1 huevo
50 g queso rallado
sal""",
"""Cuece la pasta 2 min menos de lo indicado. Escurre.|10
Pocha la cebolla, añade la carne y dórala. Agrega tomate y canela y cocina 15 min.|22
Haz bechamel: derrite la mantequilla, tuesta la harina 2 min, añade la leche y cocina 8 min. Fuera del fuego añade el huevo y la mitad del queso.|12
En una fuente pon la mitad de la pasta, la carne, el resto de la pasta y cubre con la bechamel y queso.|5
Hornea a 190 °C 25 min hasta que dore. Reposa 10 min antes de cortar.|30""")

r("souvlaki","Souvlaki de cerdo con tzatziki","Mediterránea","cerdo",35,1,1,"","cn",(590,38,40,30),
"""400 g lomo de cerdo
1 limón
1 cdta orégano
2 diente ajo
200 g yogur griego
1/2 pepino
2 pan de pita
1 tomate
1/2 cebolla morada
aceite de oliva
sal""",
"""Corta el cerdo en dados y marínalo con zumo de limón, orégano, 1 ajo, aceite y sal al menos 20 min.|5
Para el tzatziki ralla el pepino, escúrrelo y mézclalo con el yogur, el otro ajo rallado, aceite y sal.|6
Ensarta la carne en brochetas y hazla a la plancha 8-10 min girando.|10
Calienta las pitas y sirve con la carne, tzatziki, tomate y cebolla.|5""")

r("shakshuka","Shakshuka","Mediterránea","huevo",30,1,1,"v","cn",(340,17,20,21),
"""4 huevo
400 g tomate triturado
1 pimiento rojo
1 cebolla
2 diente ajo
1 cdta comino
1 cdta pimentón dulce
cilantro
pan
aceite de oliva
sal""",
"""Pocha la cebolla y el pimiento picados en una sartén con 2 cdas de aceite 8 min.|8
Añade el ajo, el comino y el pimentón y rehoga 1 min.|1
Incorpora el tomate, sala y cocina 10 min hasta que espese.|10
Haz 4 huecos, casca los huevos y cocina tapado 6-8 min.|8
Espolvorea cilantro y sirve con pan para mojar.|2""")

r("falafel","Falafel con hummus y pita","Mediterránea","legumbre",45,2,1,"v","cn",(640,22,72,30),
"""400 g garbanzos cocidos
1/2 cebolla
2 diente ajo
perejil
cilantro
1 cdta comino
2 cda harina
1 cda tahini
1 limón
2 pan de pita
1 tomate
aceite de girasol
sal""",
"""Seca bien la mitad de los garbanzos. Tritúralos (sin dejar puré) con la cebolla, 1 ajo, perejil, cilantro, comino, harina y sal.|8
Forma bolitas aplanadas y enfría 15 min.|15
Para el hummus tritura el resto de garbanzos con tahini, limón, el otro ajo, aceite, sal y un poco de agua.|5
Fríe los falafel en aceite caliente 3-4 min hasta que doren. Escurre.|10
Sirve en pita con hummus y tomate.|4""")

r("cuscus","Cuscús con pollo y verduras","Mediterránea","pollo",35,1,1,"","cn",(560,38,65,15),
"""300 g pechuga de pollo
150 g cuscús
1 calabacín
1 zanahoria
1 cebolla
100 g garbanzos cocidos
1 cdta ras el hanout
300 ml caldo de pollo
aceite de oliva
sal""",
"""Corta el pollo en dados, salpimienta y dóralo con aceite. Reserva.|7
Saltea la cebolla, la zanahoria y el calabacín en dados 8 min. Añade el ras el hanout, el pollo y los garbanzos.|9
Vierte el caldo, cuece 5 min y separa 200 ml del caldo hirviendo.|5
Hidrata el cuscús con ese caldo, tapado, 5 min. Desgrana con un tenedor y sirve con las verduras.|7""")

r("kofta","Kofta de ternera con yogur y arroz","Mediterránea","ternera",35,1,1,"","cn",(620,36,52,30),
"""400 g carne picada de ternera
1/2 cebolla
perejil
1 cdta comino
1 cdta pimentón dulce
150 g yogur griego
1 diente ajo
150 g arroz basmati
aceite de oliva
sal""",
"""Cuece el arroz basmati con el doble de agua y sal 12 min. Reposa tapado.|14
Mezcla la carne con la cebolla rallada, perejil picado, comino, pimentón y sal.|5
Forma rollitos alargados y hazlos a la plancha 8 min girándolos.|10
Mezcla el yogur con el ajo rallado y sal. Sirve las koftas con arroz y salsa.|4""")

r("quiche","Quiche lorraine","Mediterránea","huevo",55,2,1,"","n",(620,22,30,46),
"""1 lámina masa quebrada
150 g bacon
3 huevo
200 ml nata para cocinar
100 g queso emmental rallado
1 cebolla
nuez moscada
sal""",
"""Precalienta el horno a 190 °C. Forra un molde con la masa y pínchala con un tenedor.|5
Hornea la base 10 min con peso encima (garbanzos sobre papel).|10
Dora el bacon en tiras y la cebolla picada 6 min.|6
Bate huevos, nata, queso, nuez moscada y sal. Añade el bacon y la cebolla.|4
Vierte sobre la base y hornea 25-30 min hasta que cuaje. Sirve templada con ensalada.|30""")

r("pollo-limon","Pollo al limón con orégano y patatas","Mediterránea","pollo",55,1,1,"","c",(590,42,38,28),
"""600 g contramuslos de pollo
3 patata
2 limón
3 diente ajo
1 cdta orégano
100 ml caldo de pollo
aceite de oliva
sal""",
"""Precalienta el horno a 200 °C. Corta las patatas en gajos.|6
Mezcla pollo y patatas con zumo de los limones, ajo picado, orégano, aceite y sal en una bandeja.|5
Vierte el caldo en el fondo y hornea 40 min, removiendo a mitad, hasta que se dore.|40
Sirve con el jugo de la bandeja.|2""")

r("salmon-horno","Salmón al horno con verduras","Mediterránea","pescado",30,1,3,"p","cn",(520,34,22,32),
"""2 lomo de salmón
2 patata
1 calabacín
1 pimiento rojo
1 limón
eneldo
aceite de oliva
sal""",
"""Precalienta el horno a 200 °C. Corta las patatas en rodajas finas y las verduras en trozos.|6
Hornea las verduras con aceite y sal 15 min.|15
Coloca el salmón encima con sal, eneldo y rodajas de limón. Hornea 12 min más.|12""")

r("ensalada-garbanzos","Ensalada de garbanzos","Mediterránea","legumbre",15,1,1,"v","cn",(440,17,42,22),
"""400 g garbanzos cocidos
1 tomate
1/2 pepino
1/2 pimiento rojo
1/2 cebolla morada
2 huevo
50 g aceitunas negras
perejil
aceite de oliva
vinagre
sal""",
"""Cuece los huevos 10 min y pélalos.|10
Enjuaga los garbanzos. Pica todas las verduras en daditos.|6
Mezcla todo con las aceitunas y el perejil. Aliña con aceite, vinagre y sal.|2
Sirve con el huevo en cuartos.|1""")

r("tabule","Tabulé con pollo a la plancha","Mediterránea","pollo",25,1,1,"","n",(470,36,42,17),
"""120 g cuscús
2 tomate
1/2 pepino
1/2 cebolla morada
perejil
hierbabuena
1 limón
300 g pechuga de pollo
aceite de oliva
sal""",
"""Hidrata el cuscús con 150 ml de agua hirviendo con sal, tapado, 5 min. Desgrana y enfría.|7
Pica tomate, pepino y cebolla muy fino y abundante perejil y hierbabuena.|8
Mezcla con el cuscús y aliña con zumo de limón, aceite y sal.|2
Haz el pollo a la plancha en filetes finos 6 min y sirve con el tabulé.|8""")

r("crepes-salados","Crepes de jamón y queso","Mediterránea","huevo",30,2,1,"","n",(520,26,40,28),
"""125 g harina
2 huevo
250 ml leche
20 g mantequilla
4 loncha jamón york
100 g queso rallado
1 tomate
sal""",
"""Bate la harina, los huevos, la leche, una pizca de sal y la mantequilla derretida. Reposa 10 min.|12
En una sartén antiadherente engrasada haz crepes finas, 1 min por lado.|10
Rellena cada crepe con jamón y queso, dobla en cuartos y vuelve a la sartén 1 min para fundir.|6
Sirve con tomate aliñado.|2""")

r("tortilla-calabacin","Tortilla de calabacín y cebolla","Mediterránea","huevo",25,1,1,"v","n",(330,16,10,25),
"""2 calabacín
1 cebolla
5 huevo
aceite de oliva
sal""",
"""Corta el calabacín en daditos y la cebolla en juliana.|5
Pocha ambos con 3 cdas de aceite 12 min a fuego medio. Escurre.|12
Bate los huevos con sal, mezcla con la verdura y cuaja en sartén 3 min por lado.|7""")
