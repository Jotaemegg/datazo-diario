import json, os
P = []
def add(n, slug, date, script, caption, tags, title, sources):
    P.append(dict(n=n, slug=slug, date=date, script=script, caption=caption, tags=tags, yt_title=title, sources=sources))
S = lambda say, show, emoji=(), masc=None, meme=None, sfx=None, vol=0.55: dict(say=say, show=show, emoji=list(emoji), masc=masc, meme=meme, sfx=sfx, vol=vol)
END = lambda m="feliz": S("Un dato… cada día.",[["Un dato…","W"],["CADA DÍA","Y","slam"]],["🧠"],m,sfx="tada",vol=0.45)
FOL = " ¿Lo sabías? 👇 Síguenos para un dato curioso cada día."

add(22,"jirafas","2026-12-11",[
 S("Las jirafas duermen menos de dos horas al día.",[["Las jirafas duermen","W"],["MENOS DE 2 HORAS","Y","box"]],["🦒","😴"],"shock",sfx="vine_boom"),
 S("Y no de corrido: en siestas de pocos minutos, muchas veces de pie.",[["Siestas de","W"],["POCOS MINUTOS","C","slam"],["y de pie","W"]],["⏱️"],"dormido",sfx="ronquido",vol=0.5),
 S("En la sabana, dormir mucho rato las haría presa fácil.",[["Dormir mucho =","W"],["PRESA FÁCIL","P","box"]],["🦁"],meme="gato_intenso",sfx="suspenso",vol=0.45),
 END("risa")],
 "Las jirafas salvajes duermen menos de 2 horas al día 🦒😴 Y lo hacen en siestas de pocos minutos, muchas veces de pie, para no ser presa fácil."+FOL,
 ["datoscuriosos","sabiasque","animales","jirafas","naturaleza","aprendeentiktok"],"Las jirafas duermen MENOS de 2 horas al día 🦒 #shorts","Frontiers for Young Minds (2023); San Diego Zoo")

add(23,"plantas","2026-12-12",[
 S("Las plantas hacen ruido cuando sufren.",[["Las plantas hacen","W"],["RUIDO","Y","box"],["cuando sufren","W"]],["🌱","🔊"],"shock",sfx="vine_boom"),
 S("Un estudio grabó tomates y tabaco con sed: hacían decenas de clics por hora.",[["Con sed:","W"],["DECENAS DE CLICS","C","slam"],["por hora","W"]],["🍅","💧"],"pensando",sfx="pop",vol=0.6),
 S("Son ultrasonidos: tú no los oyes, pero algunos animales probablemente sí.",[["Ultrasonidos:","W"],["TÚ NO LOS OYES","P","box"]],["🦇"],meme="hamster_curioso",sfx="huh_pregunta",vol=0.6),
 END("eureka")],
 "Las plantas hacen ruido cuando sufren 🌱🔊 Investigadores de la Universidad de Tel Aviv grabaron tomates y tabaco con sed: emitían decenas de clics ultrasónicos por hora."+FOL,
 ["datoscuriosos","sabiasque","ciencia","plantas","naturaleza","aprendeentiktok"],"Las plantas hacen RUIDO cuando sufren 🌱 #shorts","Khait et al., Cell (2023); Universidad de Tel Aviv")

add(24,"adn","2026-12-13",[
 S("El ADN de tu cuerpo, estirado, iría al Sol y volvería cientos de veces.",[["Tu ADN estirado iría","W"],["AL SOL","Y","box"],["y volvería","W"]],["🧬","☀️"],"shock",sfx="boom_dramatico"),
 S("Cada célula guarda unos dos metros de ADN enrollado.",[["Cada célula:","W"],["2 METROS","C","slam"],["de ADN","W"]],["📏"],"pensando",sfx="riser",vol=0.4),
 S("Y tienes billones de células: el total suma miles de millones de kilómetros.",[["Total:","W"],["MILES DE MILLONES","P","box"],["de kilómetros","W"]],["🤯"],meme="shock_gato",sfx="gasp"),
 END()],
 "El ADN de tu cuerpo, estirado, iría al Sol y volvería cientos de veces 🧬☀️ Cada célula guarda unos 2 metros, y tienes billones de células."+FOL,
 ["datoscuriosos","sabiasque","ciencia","cuerpohumano","adn","aprendeentiktok"],"Tu ADN llegaría AL SOL y volvería 🧬 #shorts","NIH (NIGMS); McGraw Hill Encyclopedia of Science")

add(25,"hormigas","2026-12-14",[
 S("Las hormigas no tienen pulmones.",[["Las hormigas","W"],["NO TIENEN PULMONES","Y","box"]],["🐜","🫁"],"shock",sfx="vine_boom"),
 S("Respiran por agujeritos a los lados del cuerpo, llamados espiráculos.",[["Respiran por","W"],["AGUJERITOS","C","slam"]],["🕳️"],"sospecha",sfx="huh_gato",vol=0.7),
 S("De ahí, unos tubos llevan el aire directo a cada parte de su cuerpo.",[["Tubos que llevan","W"],["AIRE DIRECTO","P","box"]],["💨"],meme="hamster_sorprendido",sfx="silbato_slide",vol=0.5),
 END("eureka")],
 "Las hormigas no tienen pulmones 🐜 Respiran por agujeritos a los lados del cuerpo (espiráculos) y unos tubos llevan el aire directo a cada parte."+FOL,
 ["datoscuriosos","sabiasque","animales","hormigas","insectos","aprendeentiktok"],"Las hormigas NO tienen pulmones 🐜 #shorts","Smithsonian (Insect Zoo); Ask a Biologist (ASU)")

add(26,"eiffel","2026-12-15",[
 S("La Torre Eiffel no mide lo mismo todo el año.",[["La Torre Eiffel","W"],["CAMBIA DE TAMAÑO","Y","box"]],["🗼","📏"],"shock",sfx="vine_boom"),
 S("Con el calor del verano, su hierro se dilata y la torre se estira.",[["En verano se","W"],["ESTIRA","C","slam"]],["☀️","🔥"],"pensando",sfx="riser",vol=0.4),
 S("Y como el sol calienta un solo lado, hasta se inclina un poco alejándose de él.",[["Hasta se","W"],["INCLINA","P","box"],["lejos del sol","W"]],["↗️"],meme="cabra_juzgando",sfx="huh_pregunta",vol=0.6),
 END("risa")],
 "La Torre Eiffel no mide lo mismo todo el año 🗼 Con el calor su hierro se dilata y la torre se estira; en invierno se encoge. Y hasta se inclina un poco alejándose del sol."+FOL,
 ["datoscuriosos","sabiasque","ciencia","fisica","torreeiffel","aprendeentiktok"],"La Torre Eiffel CRECE en verano 🗼 #shorts","Sitio oficial Tour Eiffel; The Conversation")

add(27,"ajolotes","2026-12-16",[
 S("El ajolote puede regenerar partes de su cerebro.",[["El ajolote regenera","W"],["SU CEREBRO","Y","box"]],["🦎","🧠"],"shock",sfx="anime_wow",vol=0.5),
 S("Y también patas, la médula espinal y hasta partes del corazón.",[["Patas, médula y","W"],["CORAZÓN","P","slam"]],["❤️","🦵"],"eureka",sfx="ding"),
 S("Por eso los científicos lo estudian para entender la regeneración.",[["Lo estudian","W"],["CIENTÍFICOS","C","box"]],["🔬"],meme="pensando_mono",sfx="huh_hombre",vol=0.5),
 END()],
 "El ajolote puede regenerar partes de su cerebro 🦎🧠 Y también patas, médula espinal y partes del corazón. Por eso la ciencia lo estudia."+FOL,
 ["datoscuriosos","sabiasque","animales","ajolote","ciencia","aprendeentiktok"],"El ajolote REGENERA su cerebro 🦎 #shorts","Smithsonian Magazine; National Geographic")

add(28,"estrellamar","2026-12-17",[
 S("Las estrellas de mar no tienen cerebro.",[["Las estrellas de mar","W"],["NO TIENEN CEREBRO","Y","box"]],["⭐","🧠"],"shock",sfx="vine_boom"),
 S("En su lugar tienen una red de nervios repartida por todo el cuerpo.",[["Una red de","W"],["NERVIOS","C","slam"],["por todo el cuerpo","W"]],["🕸️"],"pensando",sfx="glitch",vol=0.4),
 S("Y tampoco tienen sangre: usan agua de mar para moverse.",[["Tampoco tienen","W"],["SANGRE","P","box"]],["🌊"],meme="shock_gato",sfx="gasp"),
 END("risa")],
 "Las estrellas de mar no tienen cerebro ⭐ Tienen una red de nervios por todo el cuerpo, y tampoco tienen sangre: usan agua de mar para moverse."+FOL,
 ["datoscuriosos","sabiasque","animales","oceano","estrelladamar","aprendeentiktok"],"Las estrellas de mar NO tienen cerebro ⭐ #shorts","NOAA Ocean Service; Smithsonian Ocean")

add(29,"gatos","2026-12-18",[
 S("Los gatos no pueden sentir el sabor dulce.",[["Los gatos no sienten","W"],["LO DULCE","Y","box"]],["🐱","🍬"],"shock",sfx="vine_boom"),
 S("Les falta el receptor que detecta el azúcar: su gen no funciona.",[["Su gen del dulce","W"],["NO FUNCIONA","C","slam"]],["🧬","❌"],"pensando",sfx="error_buzzer",vol=0.45),
 S("Como son carnívoros puros, nunca lo necesitaron.",[["Carnívoros","W"],["PUROS","P","box"]],["🥩"],meme="mirada_seria_gato",sfx="huh_gato",vol=0.7),
 END("risa")],
 "Los gatos no pueden sentir el sabor dulce 🐱🍬 Les falta el receptor que detecta el azúcar porque su gen no funciona. Como son carnívoros puros, nunca lo necesitaron."+FOL,
 ["datoscuriosos","sabiasque","gatos","animales","ciencia","aprendeentiktok"],"Los gatos NO sienten lo dulce 🐱 #shorts","Li et al., PLoS Genetics (2005); Monell Chemical Senses Center")

add(30,"colibries","2026-12-19",[
 S("Los colibríes pueden volar hacia atrás.",[["Los colibríes vuelan","W"],["HACIA ATRÁS","Y","box"]],["🐦","⏪"],"shock",sfx="anime_wow",vol=0.5),
 S("Baten las alas decenas de veces por segundo, en forma de ocho.",[["Alas en forma de","W"],["OCHO","C","slam"]],["♾️"],"pensando",sfx="riser",vol=0.4),
 S("Así pueden quedarse quietos en el aire, como un helicóptero.",[["Quietos en el aire","W"],["COMO HELICÓPTERO","P","box"]],["🚁"],meme="sorprendido_mono",sfx="gasp"),
 END()],
 "Los colibríes pueden volar hacia atrás 🐦⏪ Baten las alas decenas de veces por segundo en forma de ocho, y así se quedan quietos en el aire como un helicóptero."+FOL,
 ["datoscuriosos","sabiasque","aves","colibri","animales","aprendeentiktok"],"Los colibríes vuelan HACIA ATRÁS 🐦 #shorts","Smithsonian's National Zoo; Audubon")

add(31,"tardigrados","2026-12-20",[
 S("Hay un animal que sobrevivió al vacío del espacio.",[["Un animal sobrevivió","W"],["AL ESPACIO","Y","box"]],["🐻","🚀"],"shock",sfx="boom_dramatico"),
 S("El tardígrado, u oso de agua, mide menos de un milímetro.",[["El","W"],["OSO DE AGUA","C","slam"],["menos de 1 mm","W"]],["🔬"],"pensando",sfx="pop",vol=0.6),
 S("En dos mil siete viajaron fuera de un satélite… y muchos volvieron vivos.",[["Volvieron","W"],["VIVOS","P","box"]],["🛰️"],meme="shock_gato",sfx="gasp"),
 END("eureka")],
 "Hay un animal que sobrevivió al vacío del espacio 🚀 El tardígrado (oso de agua) mide menos de 1 mm. En 2007 viajaron fuera de un satélite y muchos volvieron vivos."+FOL,
 ["datoscuriosos","sabiasque","ciencia","espacio","tardigrado","aprendeentiktok"],"Este animal SOBREVIVIÓ al espacio 🚀 #shorts","Jönsson et al., Current Biology (2008); misión FOTON-M3")

add(32,"luna","2026-12-21",[
 S("La Luna se aleja de la Tierra cada año.",[["La Luna se","W"],["ALEJA","Y","box"],["cada año","W"]],["🌙","🌍"],"shock",sfx="vine_boom"),
 S("Unos tres coma ocho centímetros: más o menos lo que crecen tus uñas.",[["Unos","W"],["3,8 CM","C","slam"],["al año","W"]],["💅"],"pensando",sfx="reloj_tictac",vol=0.4),
 S("Lo medimos con láseres que rebotan en espejos dejados por el Apolo.",[["Láser +","W"],["ESPEJOS DEL APOLO","P","box"]],["🔦","🪞"],meme="buho_ojos",sfx="anime_wow",vol=0.5),
 END()],
 "La Luna se aleja de la Tierra unos 3,8 cm cada año 🌙 Más o menos lo que crecen tus uñas. Se mide con láseres que rebotan en espejos que dejaron las misiones Apolo."+FOL,
 ["datoscuriosos","sabiasque","espacio","luna","ciencia","aprendeentiktok"],"La Luna se ALEJA de la Tierra cada año 🌙 #shorts","NASA; Lunar Laser Ranging")

add(33,"avestruz","2026-12-22",[
 S("El ojo del avestruz es más grande que su cerebro.",[["Su ojo es más grande","W"],["QUE SU CEREBRO","Y","box"]],["👁️","🧠"],"shock",sfx="vine_boom"),
 S("Mide unos cinco centímetros: el ojo más grande de cualquier animal terrestre.",[["El ojo más grande","W"],["EN TIERRA","C","slam"]],["🦤"],"pensando",sfx="camara",vol=0.5),
 S("Así detecta depredadores a kilómetros de distancia.",[["Ve a","W"],["KILÓMETROS","P","box"]],["🔭"],meme="gato_intenso",sfx="suspenso",vol=0.45),
 END("risa")],
 "El ojo del avestruz es más grande que su cerebro 👁️ Mide unos 5 cm, el más grande de cualquier animal terrestre, y le permite ver depredadores a kilómetros."+FOL,
 ["datoscuriosos","sabiasque","animales","aves","avestruz","aprendeentiktok"],"Su OJO es más grande que su CEREBRO 👁️ #shorts","San Diego Zoo; Encyclopaedia Britannica")

add(34,"osopolar","2026-12-23",[
 S("Los osos polares tienen la piel negra.",[["Los osos polares tienen","W"],["PIEL NEGRA","Y","box"]],["🐻‍❄️","⚫"],"shock",sfx="vine_boom"),
 S("Y su pelo no es blanco: es transparente y hueco.",[["Su pelo es","W"],["TRANSPARENTE","C","slam"]],["🧊"],"sospecha",sfx="huh_gato",vol=0.7),
 S("Se ve blanco porque refleja la luz, igual que la nieve.",[["Se ve blanco por","W"],["LA LUZ","P","box"]],["❄️"],meme="buho_ojos",sfx="gasp"),
 END()],
 "Los osos polares tienen la piel negra 🐻‍❄️ Y su pelo no es blanco: es transparente y hueco. Se ve blanco porque refleja la luz, igual que la nieve."+FOL,
 ["datoscuriosos","sabiasque","animales","osopolar","naturaleza","aprendeentiktok"],"Los osos polares tienen la piel NEGRA 🐻‍❄️ #shorts","Polar Bears International; National Geographic")

add(35,"mariposas","2026-12-24",[
 S("Las mariposas saborean con las patas.",[["Las mariposas saborean","W"],["CON LAS PATAS","Y","box"]],["🦋","🦶"],"shock",sfx="vine_boom"),
 S("Tienen sensores de sabor en los pies.",[["Sensores de sabor","W"],["EN LOS PIES","C","slam"]],["👅"],"risa",sfx="boing",vol=0.5),
 S("Al pararse en una hoja, la prueban para saber si sirve para poner sus huevos.",[["Prueban la hoja","W"],["PARA SUS HUEVOS","P","box"]],["🍃","🥚"],meme="hamster_curioso",sfx="huh_pregunta",vol=0.6),
 END()],
 "Las mariposas saborean con las patas 🦋 Tienen sensores de sabor en los pies, y al pararse en una hoja la prueban para saber si sirve para poner sus huevos."+FOL,
 ["datoscuriosos","sabiasque","animales","mariposas","insectos","aprendeentiktok"],"Las mariposas saborean CON LAS PATAS 🦋 #shorts","Smithsonian; Natural History Museum (Londres)")

add(36,"marte","2026-12-25",[
 S("En Marte los atardeceres son azules.",[["En Marte el atardecer es","W"],["AZUL","C","box"]],["🔴","🌅"],"shock",sfx="anime_wow",vol=0.5),
 S("De día su cielo se ve rojizo por el polvo.",[["De día:","W"],["CIELO ROJIZO","P","slam"]],["🌫️"],"pensando",sfx="riser",vol=0.4),
 S("Pero al atardecer, ese mismo polvo deja pasar sobre todo la luz azul.",[["Al atardecer,","W"],["LUZ AZUL","C","box"]],["🔵"],meme="sorprendido_mono",sfx="gasp"),
 END("eureka")],
 "En Marte los atardeceres son azules 🔴🌅 De día el polvo pinta el cielo de rojizo, pero al atardecer ese mismo polvo deja pasar sobre todo la luz azul. Lo fotografiaron los rovers de la NASA."+FOL,
 ["datoscuriosos","sabiasque","espacio","marte","nasa","aprendeentiktok"],"En Marte el atardecer es AZUL 🔴 #shorts","NASA (Curiosity, Spirit)")

add(37,"ornitorrinco","2026-12-26",[
 S("El ornitorrinco brilla bajo luz ultravioleta.",[["El ornitorrinco","W"],["BRILLA","Y","box"],["con luz UV","W"]],["🦆","💡"],"shock",sfx="glitch",vol=0.45),
 S("Su pelaje marrón se ve de color verde azulado.",[["Se ve","W"],["VERDE AZULADO","C","slam"]],["💚"],"eureka",sfx="ding"),
 S("Los científicos lo descubrieron en dos mil veinte, revisando ejemplares de museo.",[["Descubierto en","W"],["2020","P","box"]],["🏛️"],meme="pensando_mono",sfx="huh_hombre",vol=0.5),
 END("risa")],
 "El ornitorrinco brilla bajo luz ultravioleta 🦆💡 Su pelaje marrón se ve verde azulado. Lo descubrieron en 2020 revisando ejemplares de museo."+FOL,
 ["datoscuriosos","sabiasque","animales","ornitorrinco","ciencia","aprendeentiktok"],"El ornitorrinco BRILLA en la oscuridad 🦆 #shorts","Anich et al., Mammalia (2020)")

if __name__ == "__main__":
    for p in P:
        d = f"{p['n']:02d}_{p['slug']}"; os.makedirs(d, exist_ok=True)
        json.dump(p, open(os.path.join(d, "plan.json"), "w"), ensure_ascii=False, indent=1)
        t=" ".join(s["say"] for s in p["script"]); print(d, len(t.split()), "palabras")
