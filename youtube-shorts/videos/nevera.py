"""¿Cómo funciona la nevera? No crea frío: saca el calor."""
import numpy as np

from doodle import E, Escena, T, curva, flecha, linea, rect
from volumen import Iso, L, S, cilindro, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VOZ, calor, cruz, cta, metadatos, pregunta, serpentin,
                          termometro, tubo)

SLUG = "004-nevera"
YOUTUBE = metadatos(
    "Tu nevera NO crea frío 🥶 (hace esto)",
    "Tu nevera no fabrica frío: saca el calor de dentro y lo tira por detrás. Compresor, rejilla trasera, "
    "tubo estrecho y evaporador: así funciona el ciclo de refrigeración. 🧊\n\n"
    "¿Has tocado alguna vez la parte de atrás de tu nevera? Te leo 👇",
    ["nevera", "frigorífico", "refrigerador", "cómo funciona", "física"],
    "Tu nevera NO crea frío 🥶 Saca el calor de dentro y lo tira por detrás 🔥 ¿Lo sabías? 👇",
)

FRIO, CALIENTE, TIBIO, SUCCION = "#4ea8de", "#e63946", "#f4a261", "#90c2ff"
VOZ, VELOCIDAD = VOZ, VELOCIDAD


def armario():
    """Nevera en corte con su interior, estantes y comida."""
    cab = rect(150, 500, 560, 920, r=30)[0]
    interior = rect(190, 540, 480, 840, r=16)[0]
    lado = np.array([(710, 500), (748, 478), (748, 1398), (710, 1420)])
    techo = np.array([(165, 500), (195, 478), (748, 478), (710, 500)])
    els = [
        S(np.array([(130, 1400), (760, 1400), (790, 1440), (110, 1440)]), "#000000", alfa=55, blur=20, capa=-5),
        S(techo, ("lineal", (0, 478), (0, 500), ["#ffffff", "#e9ecef"]), capa=0),
        S(lado, ("lineal", (710, 0), (748, 0), ["#ced4da", "#868e96"]), capa=0),
        S(cab, ("lineal", (150, 0), (710, 0), ["#ffffff", "#f1f3f5", "#dee2e6"]), capa=0),
        S(interior, ("lineal", (0, 540), (0, 1380), ["#f1f8ff", "#cfe6fb"]), capa=1),
        L([cab, interior, lado, techo], capa=1, vel=3600),
    ]
    for y in (860, 1120):
        els.append(S(rect(190, y - 6, 480, 12, r=4)[0], "#bde0fe", alfa=200, capa=2))
        els.append(L([np.array([(190, y), (670, y)])], capa=2, ancho=5))
    # comida
    els += cilindro(290, 725, 30, 10, 135, "#52b788", capa=3)
    els += cilindro(290, 700, 12, 5, 30, "#2d6a4f", capa=4, borde=False)
    els += esfera(440, 815, 42, "#e63946", capa=3)
    queso = Iso(580, 790, esc=0.55)
    els += queso.caja(-40, -40, 0, 120, 90, 60, "#ffd166", capa=3)
    els += cilindro(300, 950, 55, 18, 160, "#ffd6a5", capa=3)
    els += cilindro(300, 935, 58, 18, 22, "#e76f51", capa=4)
    els += esfera(470, 1075, 40, "#f77f00", capa=3)
    els += esfera(560, 1075, 40, "#f77f00", capa=3)
    els += esfera(330, 1315, 62, "#70e000", capa=3)
    els += esfera(470, 1325, 55, "#38b000", capa=3)
    return els


def circuito():
    els = []
    els += tubo([(870, 1290), (930, 1245), (930, 1180)], CALIENTE, ancho=16, suave=False)
    els += tubo(serpentin(930, 790, 1180, 660, 10), "#343a40", ancho=14, suave=False, vel=2600)
    els += tubo([(790, 660), (755, 640), (755, 590), (700, 575), (640, 580)], "#a2d2ff", ancho=8, suave=False)
    els += tubo(serpentin(640, 260, 580, 690, 9, vertical=True), FRIO, ancho=14, suave=False, vel=2600)
    els += tubo([(260, 580), (260, 450), (985, 450), (985, 1370), (940, 1370)], SUCCION, ancho=14, suave=False,
                vel=2600)
    els += [sombra(880, 1410, 95, 18)]
    els += cilindro(870, 1290, 70, 22, 110, "#495057")
    flechas = (flecha((930, 1235), (930, 1195), cabeza=22) + flecha((700, 450), (760, 450), cabeza=22)
               + flecha((985, 900), (985, 960), cabeza=22) + flecha((720, 577), (690, 576), cabeza=22))
    els.append(E(flechas, color="#212529", ancho=6, capa=30))
    return els


def escenas():
    # 1 · gancho
    w, d, h = 320, 280, 620
    iso = Iso(523, 1140)
    fr = iso.frente(0, 0, 0, w, d, h)
    e1 = Escena(
        "Tu nevera no crea frío. Lo que hace es mucho más curioso: saca el calor de dentro y lo tira fuera.",
        [
            S(iso.pts([(-30, -20, 0), (w + 40, -20, 0), (w + 40, d + 60, 0), (-30, d + 60, 0)]), "#000000",
              alfa=55, blur=26, capa=-5),
            *iso.caja(0, 0, 0, w, d, h, "#f1f3f5"),
            L(fr([np.array([(8, 205), (312, 205)])]), capa=2),
            S(fr(rect(270, 60, 18, 110, r=8))[0], ("lineal", (0, 600), (0, 800), ["#f8f9fa", "#868e96"]), capa=3),
            S(fr(rect(270, 250, 18, 220, r=8))[0], ("lineal", (0, 800), (0, 1100), ["#f8f9fa", "#868e96"]), capa=3),
            T("¿frío?", (230, 590), tam=120, color=AZUL, cue="frío"),
            cruz(230, 590, tam=1.0, cue="frío", delay=0.6),
            *calor(800, 640, n=4, sep=45, cue="calor", alto=130),
            E(flecha((640, 900), (920, 900)), color=ROJO, ancho=10, cue="fuera"),
            T("¡FUERA!", (860, 990), tam=90, color=ROJO, cue="fuera", delay=0.3),
        ],
    )

    # 2 · circuito
    e2 = Escena(
        "Todo empieza con un gas especial, el refrigerante, que viaja por un circuito de tubos "
        "escondido dentro y detrás de la nevera.",
        armario() + circuito() + [
            T("gas refrigerante", (390, 1500), tam=75, color=AZUL, cue="refrigerante"),
        ],
    )

    # 3 · compresor
    e3 = Escena(
        "Primero, el compresor, ese motor que oyes zumbar, aprieta el gas. Y al apretarlo, se calienta muchísimo.",
        [
            S(rect(780, 1240, 180, 200, r=90)[0], ROJO, alfa=110, blur=40, capa=-1, cue="calienta"),
            *calor(870, 1250, n=3, sep=40, cue="calienta", alto=80, delay=0.2),
            T("COMPRESOR", (860, 1505), tam=70, color="#212529", cue="compresor", fuente="Nunito-ExtraBold.ttf"),
            T("¡se calienta!", (620, 1190), tam=85, color=ROJO, cue="calienta"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("compresor", 800, 1280, 1.6)],
        continuar=True,
    )

    # 4 · rejilla trasera (condensador)
    e4 = Escena(
        "Ese gas caliente pasa por la rejilla negra de atrás, y ahí suelta su calor a la cocina. "
        "Por eso la parte trasera de la nevera está calentita.",
        [
            S(rect(770, 640, 180, 560, r=40)[0], ROJO, alfa=90, blur=40, capa=-1, cue="rejilla"),
            *calor(860, 630, n=4, sep=40, cue="suelta", alto=120),
            T("rejilla de atrás", (860, 1225), tam=62, color="#212529", cue="rejilla"),
            T("¡calentita!", (620, 760), tam=80, color=ROJO, cue="calentita"),
        ],
        camara=[(0.0, 800, 1280, 1.6), ("rejilla", 840, 920, 1.45), ("trasera", 540, 1000, 1.0)],
        continuar=True,
    )

    # 5 · tubo estrecho
    e5 = Escena(
        "Después, el gas pasa por un tubo estrechito, pierde presión de golpe, y entra en el interior de la nevera.",
        [
            E(flecha((640, 945), (745, 630), cabeza=24), color=AZUL, ancho=6, cue="tubo", capa=30),
            T("tubo estrecho", (560, 990), tam=62, color=AZUL, cue="tubo"),
            T("¡menos presión!", (440, 1470), tam=78, color=AZUL, cue="presión"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("tubo", 640, 800, 1.55), ("interior", 540, 1000, 1.0)],
        continuar=True,
    )

    # 6 · evaporador
    copos = []
    for x, y in [(330, 740), (520, 735), (610, 760), (230, 760)]:
        for a in (0, 60, 120):
            c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
            copos += linea((x - 18 * c, y - 18 * s), (x + 18 * c, y + 18 * s))
    e6 = Escena(
        "Ahí se evapora, como el sudor en tu piel. Y al evaporarse, absorbe el calor de la comida. Así se enfría.",
        [
            S(rect(240, 560, 420, 150, r=60)[0], FRIO, alfa=90, blur=30, capa=-1, cue="evapora"),
            E(copos, color=FRIO, ancho=5, cue="evapora", capa=30),
            T("como el sudor", (500, 965), tam=72, color="#495057", cue="sudor"),
            E(flecha((440, 770), (440, 712), cabeza=18) + flecha((290, 715), (300, 705), cabeza=14)
              + flecha((580, 770), (580, 712), cabeza=18), color="#f77f00", ancho=6, cue="absorbe", capa=30),
            T("¡se enfría!", (450, 1460), tam=90, color=AZUL, cue="enfría"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("evapora", 450, 800, 1.45), ("enfría", 540, 1000, 1.0)],
        continuar=True,
    )

    # 7 · ciclo
    e7 = Escena(
        "Y el ciclo vuelve a empezar, una y otra vez, sacando calor de dentro hacia fuera.",
        [
            T("calor fuera", (880, 560), tam=70, color=ROJO, cue="calor"),
            T("frío dentro", (430, 1460), tam=70, color=AZUL, cue="calor", delay=0.5),
        ],
        continuar=True,
    )

    # 8 · dato curioso
    w8, d8, h8 = 280, 250, 560
    i8 = Iso(470, 1110)
    f8 = i8.frente(0, 0, 0, w8, d8, h8)
    hueco = f8(rect(18, 18, 244, 524, r=6))[0]
    aire = []
    for v in (150, 300, 450):
        p0 = f8([np.array([(140.0, float(v))])])[0][0]
        aire += curva([p0, (p0[0] - 80, p0[1] + 30), (p0[0] - 160, p0[1] + 10), (p0[0] - 240, p0[1] + 40)])
    e8 = Escena(
        "Dato curioso: si dejas la nevera abierta para enfriar la cocina, conseguirás justo lo contrario. "
        "La cocina se calentará, porque el motor trabaja sin parar y todo ese calor acaba fuera.",
        [
            S(i8.pts([(-60, -20, 0), (w8 + 40, -20, 0), (w8 + 40, d8 + 330, 0), (-60, d8 + 330, 0)]), "#000000",
              alfa=50, blur=26, capa=-5),
            *i8.caja(0, 0, 0, w8, d8, h8, "#f1f3f5"),
            S(hueco, ("radial", tuple(hueco.mean(axis=0)), 330, ["#ffffff", "#d6ecff", "#9cc9f0"]), capa=2),
            L([hueco] + f8([np.array([(18, 200), (262, 200)]), np.array([(18, 370), (262, 370)])]), capa=3),
            *i8.caja(-28, d8, 0, 28, 290, h8, "#e9ecef", capa=4),
            E(aire, color=FRIO, ancho=6, cue="abierta", capa=10),
            *termometro(880, 640, 520, 0.85, cue="calentará", capa=5),
            *calor(560, 560, n=3, sep=45, cue="motor", alto=110),
            T("¡MÁS CALOR!", (760, 1430), tam=95, color=ROJO, cue="calor"),
        ],
    )

    e9 = pregunta("¿Y tú, alguna vez has tocado la parte de atrás de tu nevera? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, cta()]
