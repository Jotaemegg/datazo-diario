import json, os
P = []
def add(n, slug, date, script, caption, tags, title, sources):
    P.append(dict(n=n, slug=slug, date=date, script=script, caption=caption, tags=tags, yt_title=title, sources=sources))
S = lambda say, show, emoji=(), masc=None, meme=None, sfx=None, vol=0.55: dict(say=say, show=show, emoji=list(emoji), masc=masc, meme=meme, sfx=sfx, vol=vol)

add(6,"vacas","2026-11-28",[
 S("Las vacas tienen mejores amigas.",[["Las vacas tienen","W"],["MEJOR AMIGA","P","box"]],["🐄","💕"],"feliz",sfx="aww"),
 S("Un estudio midió su ritmo cardiaco: con su amiga al lado, se calman.",[["Con su amiga al lado:","W"],["MÁS CALMA","C","slam"]],["❤️","📉"],"pensando",sfx="ding"),
 S("Con una vaca desconocida, su estrés se dispara.",[["Con una","W"],["DESCONOCIDA","Y","box"],["el estrés sube","W"]],["😰"],meme="desanimado_perro",sfx="trombon_triste",vol=0.5),
 S("Separarlas les afecta de verdad. Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"risa",sfx="yippee",vol=0.45)],
 "Las vacas tienen mejores amigas 🐄💕 Un estudio de la Universidad de Northampton midió su ritmo cardiaco: junto a su amiga se calman, y con una vaca desconocida se estresan. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","animales","vacas","ciencia","aprendeentiktok"],"Las vacas tienen MEJORES AMIGAS 🐄💕 #shorts","Krista McLennan, Univ. de Northampton (2013)")

add(7,"estomago","2026-11-29",[
 S("Tu estómago se renueva por dentro cada pocos días.",[["Tu estómago se","W"],["RENUEVA","Y","box"],["cada pocos días","W"]],["🍽️","🔄"],"shock",sfx="vine_boom"),
 S("Su ácido es tan fuerte que daña sus propias células.",[["Su ácido daña","W"],["SUS PROPIAS CÉLULAS","P","slam"]],["🧪","🔥"],"enojo",sfx="buzzer_fuerte",vol=0.45),
 S("Por eso el revestimiento se reemplaza entero cada tres a cinco días.",[["Revestimiento nuevo cada","W"],["3 A 5 DÍAS","C","box"]],["🧱"],meme="hamster_sorprendido",sfx="gasp"),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"eureka",sfx="tada",vol=0.45)],
 "Tu estómago se renueva por dentro cada pocos días 🍽️ Su ácido es tan fuerte que daña sus propias células, así que el revestimiento se reemplaza cada 3 a 5 días. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","cuerpohumano","ciencia","salud","aprendeentiktok"],"Tu estómago se RENUEVA cada pocos días 🍽️ #shorts","Univ. de Alaska (Alaska Science Forum); HowStuffWorks")

add(8,"koalas","2026-11-30",[
 S("Los koalas tienen huellas dactilares casi idénticas a las tuyas.",[["Los koalas tienen","W"],["TUS HUELLAS","Y","box"]],["🐨","👆"],"shock",sfx="vine_boom"),
 S("Ni con microscopio es fácil distinguirlas de las humanas.",[["Ni con","W"],["MICROSCOPIO","C","slam"],["se distinguen","W"]],["🔬"],"sospecha",sfx="suspenso",vol=0.45),
 S("Y no son primates: esa similitud evolucionó por separado.",[["Evolucionó","W"],["POR SEPARADO","P","box"]],["🐒","🐨"],meme="mapache_sospecha",sfx="huh_gato",vol=0.7),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"feliz",sfx="tada",vol=0.45)],
 "Los koalas tienen huellas dactilares casi idénticas a las humanas 🐨 Ni con microscopio es fácil distinguirlas, y esa similitud evolucionó por separado. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","animales","koala","ciencia","aprendeentiktok"],"Los koalas tienen huellas como las TUYAS 🐨 #shorts","PBS NOVA; Live Science (Henneberg, Univ. de Adelaida)")

add(9,"miel","2026-12-01",[
 S("La miel puede durar miles de años sin echarse a perder.",[["La miel puede durar","W"],["MILES DE AÑOS","Y","box"]],["🍯","⏳"],"shock",sfx="vine_boom"),
 S("Tiene tan poca agua y es tan ácida que casi ningún microbio sobrevive en ella.",[["Casi","W"],["NINGÚN MICROBIO","C","slam"],["sobrevive","W"]],["🦠","🚫"],"sospecha",sfx="error_buzzer",vol=0.45),
 S("En tumbas egipcias se han encontrado vasijas de miel de miles de años.",[["Miel en","W"],["TUMBAS EGIPCIAS","P","box"]],["🏺"],meme="buho_ojos",sfx="gasp"),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"feliz",sfx="tada",vol=0.45)],
 "La miel bien sellada puede durar miles de años 🍯 Tiene tan poca agua y es tan ácida que casi ningún microbio sobrevive en ella. En tumbas egipcias se hallaron vasijas de miel milenaria. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","ciencia","miel","historia","aprendeentiktok"],"La miel puede durar MILES de años 🍯 #shorts","Smithsonian Magazine; Discover Magazine")

add(10,"tiburones","2026-12-02",[
 S("Los tiburones existen desde antes que los árboles.",[["Los tiburones son","W"],["MÁS VIEJOS","Y","box"],["que los árboles","W"]],["🦈","🌳"],"shock",sfx="dun_dun_dun"),
 S("Aparecieron hace unos cuatrocientos cincuenta millones de años.",[["Tiburones:","W"],["450 MILLONES","C","slam"],["de años","W"]],["🦈"],"pensando",sfx="reloj_tictac",vol=0.4),
 S("Los primeros árboles llegaron hace unos trescientos ochenta y cinco millones.",[["Árboles:","W"],["385 MILLONES","P","box"]],["🌳"],meme="cabra_juzgando",sfx="huh_pregunta",vol=0.6),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"eureka",sfx="tada",vol=0.45)],
 "Los tiburones existen desde antes que los árboles 🦈🌳 Aparecieron hace unos 450 millones de años; los primeros árboles, hace unos 385 millones. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","tiburones","animales","ciencia","aprendeentiktok"],"Los tiburones son MÁS VIEJOS que los árboles 🦈 #shorts","Discover Wildlife (BBC); Smithsonian Magazine")

add(11,"ballena","2026-12-03",[
 S("El corazón de la ballena azul pesa como un piano.",[["El corazón de la","W"],["BALLENA AZUL","C","box"],["pesa como un","W"],["PIANO","Y","slam"]],["🐋","🎹"],"shock",sfx="boom_dramatico"),
 S("Unos ciento ochenta kilos, y bombea unos doscientos litros de sangre por latido.",[["Unos","W"],["180 KILOS","P","box"],["por latido: ~200 litros","W"]],["❤️","🩸"],"pensando",sfx="redoble",vol=0.4),
 S("Su latido se puede escuchar a kilómetros de distancia.",[["Se oye a","W"],["KILÓMETROS","Y","slam"]],["👂"],meme="hamster_sorprendido",sfx="gasp"),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"feliz",sfx="tada",vol=0.45)],
 "El corazón de la ballena azul pesa como un piano 🐋❤️ Unos 180 kilos, bombea cientos de litros de sangre por latido y su latido se oye a kilómetros. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","animales","oceano","ballenaazul","aprendeentiktok"],"El corazón de la ballena azul pesa como un PIANO 🐋 #shorts","NOAA Fisheries; Guinness World Records")

add(12,"abejas","2026-12-04",[
 S("Las abejas pueden reconocer rostros humanos.",[["Las abejas","W"],["RECONOCEN","Y","box"],["tu cara","W"]],["🐝","👤"],"shock",sfx="vine_boom"),
 S("En un experimento aprendieron a elegir una cara entre varias fotos.",[["Eligieron una cara","W"],["ENTRE VARIAS","C","slam"]],["📸"],"sospecha",sfx="camara",vol=0.5),
 S("Y la recordaban días después, con un cerebro más pequeño que un grano de arroz.",[["La recordaban","W"],["DÍAS DESPUÉS","P","box"]],["🧠","🍚"],meme="buho_ojos",sfx="oh_my_god",vol=0.5),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"risa",sfx="tada",vol=0.45)],
 "Las abejas pueden reconocer rostros humanos 🐝 En un experimento aprendieron a elegir una cara entre varias fotos y la recordaban días después. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","abejas","animales","ciencia","aprendeentiktok"],"Las abejas RECONOCEN tu cara 🐝 #shorts","Dyer et al., Journal of Experimental Biology (2005); Scientific American")

add(13,"astronautas","2026-12-05",[
 S("Los astronautas crecen en el espacio.",[["Los astronautas","W"],["CRECEN","Y","box"],["en el espacio","W"]],["🧑‍🚀","📏"],"shock",sfx="vine_boom"),
 S("Sin gravedad, la columna se estira y pueden ganar hasta un tres por ciento de altura.",[["Hasta","W"],["+3 %","C","slam"],["de altura","W"]],["🦴"],"pensando",sfx="riser",vol=0.45),
 S("Pero al volver a la Tierra, la gravedad los encoge otra vez.",[["Al volver:","W"],["SE ENCOGEN","P","box"]],["🌍"],meme="triste_perro",sfx="trombon_triste",vol=0.5),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"risa",sfx="tada",vol=0.45)],
 "Los astronautas crecen en el espacio 🧑‍🚀📏 Sin gravedad la columna se estira y pueden ganar hasta un 3 % de altura… pero al volver a la Tierra se encogen otra vez. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","espacio","nasa","ciencia","aprendeentiktok"],"Los astronautas CRECEN en el espacio 🧑‍🚀 #shorts","NASA; Space.com")

add(14,"cuervos","2026-12-06",[
 S("Los cuervos recuerdan tu cara… y te guardan rencor.",[["Los cuervos","W"],["RECUERDAN","Y","box"],["tu cara","W"]],["🐦","😠"],"sospecha",sfx="dun_dun_dun"),
 S("Un científico los capturó usando una máscara.",[["Lo capturó un tipo con","W"],["MÁSCARA","P","slam"]],["🎭"],"serio",sfx="suspenso",vol=0.45),
 S("Años después, al verla, los cuervos lo atacaban a gritos… y hasta otros cuervos se unían.",[["Años después:","W"],["LO ATACABAN","C","box"]],["📢"],meme="perro_furioso",sfx="airhorn",vol=0.4),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"enojo",sfx="tada",vol=0.45)],
 "Los cuervos recuerdan tu cara… y te guardan rencor 🐦 Un científico los capturó con una máscara y, años después, al verla lo atacaban a gritos. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","cuervos","animales","ciencia","aprendeentiktok"],"Los cuervos RECUERDAN tu cara (y te odian) 🐦 #shorts","John Marzluff, Univ. de Washington; Discover Magazine")

add(15,"sonido","2026-12-07",[
 S("En el espacio nadie puede escucharte gritar.",[["En el espacio","W"],["NADIE TE OYE","P","box"]],["🌌","🔇"],"grito",sfx="faaah",vol=0.4),
 S("El sonido necesita aire, agua o algo que vibre para viajar.",[["El sonido necesita","W"],["ALGO QUE VIBRE","C","slam"]],["🌬️","💧"],"pensando",sfx="burbuja_pop",vol=0.5),
 S("Y el espacio es casi un vacío total: allí reina el silencio.",[["Casi vacío:","W"],["SILENCIO","Y","box"]],["🤫"],meme="gato_negro_misterio",sfx="glitch",vol=0.4),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"feliz",sfx="tada",vol=0.45)],
 "En el espacio nadie puede escucharte gritar 🌌🔇 El sonido necesita aire, agua o algo que vibre para viajar, y el espacio es casi un vacío total. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","espacio","fisica","ciencia","aprendeentiktok"],"En el espacio NADIE te oye gritar 🌌 #shorts","NASA")

add(18,"rayo","2026-12-08",[
 S("Un rayo es cinco veces más caliente que la superficie del Sol.",[["Un rayo es","W"],["5 VECES","Y","box"],["más caliente que el Sol","W"]],["⚡","☀️"],"shock",sfx="boom_dramatico"),
 S("Calienta el aire a unos treinta mil grados en una fracción de segundo.",[["El aire llega a","W"],["30.000 °C","P","slam"]],["🌡️","🔥"],"grito",sfx="airhorn",vol=0.35),
 S("Ese aire explota hacia afuera… y eso es el trueno.",[["Ese estallido es el","W"],["TRUENO","C","box"]],["💥"],meme="gato_grito_bostezo",sfx="tubo_metal",vol=0.4),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"eureka",sfx="tada",vol=0.45)],
 "Un rayo es unas 5 veces más caliente que la superficie del Sol ⚡☀️ Calienta el aire a unos 30.000 °C en una fracción de segundo, y esa explosión de aire es el trueno. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","ciencia","clima","rayos","aprendeentiktok"],"Un rayo es 5 VECES más caliente que el Sol ⚡ #shorts","NOAA (National Weather Service, SciJinks)")

add(20,"delfines","2026-12-09",[
 S("Los delfines duermen con medio cerebro.",[["Los delfines duermen con","W"],["MEDIO CEREBRO","Y","box"]],["🐬","🧠"],"shock",sfx="vine_boom"),
 S("Una mitad descansa mientras la otra vigila y les recuerda subir a respirar.",[["Una mitad duerme,","W"],["LA OTRA VIGILA","C","slam"]],["😴","👁️"],"dormido",sfx="ronquido",vol=0.5),
 S("Por eso duermen con un ojo abierto… y pueden seguir alerta durante días.",[["Duermen con un","W"],["OJO ABIERTO","P","box"]],["👁️"],meme="gato_intenso",sfx="suspenso",vol=0.45),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"feliz",sfx="tada",vol=0.45)],
 "Los delfines duermen con medio cerebro 🐬🧠 Una mitad descansa mientras la otra vigila y les recuerda subir a respirar; por eso duermen con un ojo abierto. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","delfines","animales","oceano","aprendeentiktok"],"Los delfines duermen con MEDIO cerebro 🐬 #shorts","Live Science; Smithsonian Magazine")

add(21,"platanos","2026-12-10",[
 S("Los plátanos son ligeramente radiactivos.",[["Los plátanos son","W"],["RADIACTIVOS","Y","box"]],["🍌","☢️"],"shock",sfx="glitch",vol=0.45),
 S("Tienen potasio, y una pequeñísima parte es potasio cuarenta, que es radiactivo.",[["Culpa del","W"],["POTASIO-40","C","slam"]],["⚛️"],"pensando",sfx="riser",vol=0.4),
 S("Pero tranquilo: comer uno equivale a una dosis minúscula, y tu cuerpo elimina el exceso.",[["Dosis","W"],["MINÚSCULA","P","box"],["tranquilo","W"]],["😌"],meme="mono_relajado",sfx="aww",vol=0.5),
 S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],"risa",sfx="tada",vol=0.45)],
 "Los plátanos son ligeramente radiactivos 🍌☢️ Tienen potasio, y una pequeñísima parte es potasio-40. Pero tranquilo: la dosis es minúscula y tu cuerpo elimina el exceso. ¿Lo sabías? 👇 Síguenos para un dato curioso cada día.",
 ["datoscuriosos","sabiasque","ciencia","quimica","platano","aprendeentiktok"],"Los plátanos son RADIACTIVOS 🍌☢️ #shorts","Universidad de Groningen; EPA (dosis equivalente a un plátano)")

if __name__ == "__main__":
    for p in P:
        d = f"{p['n']:02d}_{p['slug']}"; os.makedirs(d, exist_ok=True)
        json.dump(p, open(os.path.join(d, "plan.json"), "w"), ensure_ascii=False, indent=1)
        print(d, "|", " ".join(s["say"] for s in p["script"]), "|", len(" ".join(s["say"] for s in p["script"]).split()), "palabras")
