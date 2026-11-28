"""Curiosidad del microondas, versión con volumen (pseudo-3D isométrico)."""
import math

import numpy as np

from doodle import (TINTA, E, Escena, T, arco, circulo, curva, elipse, flecha, flecha_curva, linea, onda,
                    rect)
from volumen import Iso, L, S, cilindro, disco, esfera, luz, sombra

SLUG = "003-microondas-3d"
VOZ, VELOCIDAD = "em_alex", 1.05
YOUTUBE = {
    "titulo": "¿Por qué el microondas no calienta el plato? 🤯 #shorts",
    "descripcion": (
        "El microondas no calienta \"todo\": agita las moléculas de agua unos 2.400 millones de veces "
        "por segundo. Por eso la comida se calienta y el plato casi no.\n\n"
        "#curiosidades #ciencia #comofunciona #microondas #sabiasque"
    ),
    "etiquetas": ["curiosidades", "ciencia", "cómo funciona", "microondas", "sabías que", "física"],
    "categoria": "28",
    "privacidad": "private",
}

ROJO, AZUL, NARANJA, AMARILLO = "#e63946", "#3a86ff", "#f4a261", "#ffc300"
COBRE, MARRON, PIEL = "#c8833f", "#6f4518", "#f1c27d"
ISO_R = (math.sqrt(2) * math.cos(math.radians(30)), math.sqrt(2) * math.sin(math.radians(30)))


def ell(cx, cy, rx, ry, rot=0):
    return elipse(cx, cy, rx, ry, 0, 360, rot=rot)[0]


def comida(cx, base, ancho, alto, cue=None, capa=0, anim=None):
    """Montoncito de comida con volumen."""
    c = curva([(cx - ancho, base), (cx - ancho * 0.8, base - alto * 0.75), (cx, base - alto),
               (cx + ancho * 0.8, base - alto * 0.75), (cx + ancho, base)])[0]
    fondo = ell(cx, base, ancho, ancho * 0.22)
    poly = np.vstack([c, fondo[:len(fondo) // 2]])
    return [
        S(poly, ("radial", (cx - ancho * 0.3, base - alto * 0.8), ancho * 1.4,
                 [luz(NARANJA, 0.45), NARANJA, luz(NARANJA, -0.35)], [0, 0.5, 1]), cue=cue, capa=capa, anim=anim),
        L([c], cue=cue, capa=capa, anim=anim, ancho=6),
    ]


def vapor(cx, top, n=3, sep=45, capa=0, cue=None):
    tr = []
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * sep
        tr += curva([(x, top), (x - 14, top - 40), (x + 10, top - 80), (x - 6, top - 120)])
    return [L(tr, color="#9aa0a6", ancho=5, capa=capa, cue=cue)]


def escenas():
    # ------------------------------------------------------------ 1 · gancho
    w, d, h = 560, 360, 330
    iso = Iso(453, 895)
    fr = iso.frente(0, 0, 0, w, d, h)
    ventana = fr(rect(30, 30, 360, 270, r=18))[0]
    cen_v = fr([np.array([(210.0, 165.0)])])[0][0]
    plato_c = iso.p(150, 300, 45)
    r_pl = 70
    e1 = Escena(
        "¿Por qué el microondas calienta la comida, pero el plato sale casi frío? "
        "La respuesta está en algo que ni siquiera puedes ver.",
        [
            S(iso.pts([(-30, -20, 0), (w + 50, -20, 0), (w + 50, d + 70, 0), (-30, d + 70, 0)]), "#000000",
              alfa=55, blur=28, capa=-5),
            *iso.caja(0, 0, 0, w, d, h, "#e3e7eb"),
            S(fr(rect(420, 0, 140, 330))[0], ("lineal", (0, 800), (0, 1200), ["#d5dadf", "#b9c0c7"]), capa=1),
            S(ventana, ("radial", tuple(cen_v), 260, ["#fff3c4", "#f6c35b", "#a86b1f"], [0, 0.55, 1]), capa=1),
            L(fr(rect(30, 30, 360, 270, r=18)) + fr(linea((420, 12), (420, 318))), capa=6),
            S(fr(rect(398, 70, 12, 190, r=6))[0], ("lineal", (0, 850), (0, 1150), ["#f8f9fa", "#868e96"]), capa=6),
            S(fr(rect(440, 35, 100, 45, r=6))[0], "#1f2a30", capa=6),
            S(fr(rect(448, 44, 50, 27, r=3))[0], "#52d273", alfa=200, capa=7),
            S(fr(circulo(490, 145, 32))[0], ("radial", tuple(fr([np.array([(480.0, 135.0)])])[0][0]), 40,
                                            ["#ffffff", "#adb5bd", "#495057"]), capa=6),
            L(fr(circulo(490, 145, 32) + linea((490, 145), (490, 118))), capa=7),
            S(fr(circulo(460, 230, 14) + circulo(520, 230, 14) + circulo(460, 285, 14) + circulo(520, 285, 14)),
              "#f1f3f5", capa=6),
            L(fr(circulo(460, 230, 14) + circulo(520, 230, 14) + circulo(460, 285, 14) + circulo(520, 285, 14)),
              capa=7),
            *disco(plato_c[0], plato_c[1], r_pl * ISO_R[0], r_pl * ISO_R[1], 8, "#e7f5ff", cue="comida", capa=3),
            *comida(plato_c[0], plato_c[1] + 2, 58, 52, cue="comida", capa=4),
            *vapor(plato_c[0], plato_c[1] - 70, capa=4, cue="comida"),
            S(fr([np.array([(250, 30), (300, 30), (210, 300), (160, 300)])])[0], "#ffffff", alfa=60, capa=5),
            S(fr([np.array([(320, 30), (340, 30), (250, 300), (230, 300)])])[0], "#ffffff", alfa=45, capa=5),
            L([ell(plato_c[0], plato_c[1], r_pl * ISO_R[0] + 6, r_pl * ISO_R[1] + 6)], cue="plato", color=AZUL,
              ancho=8, capa=8),
            T("¡frío!", (215, 1450), tam=100, color=AZUL, cue="frío"),
            E(flecha((240, 1390), (plato_c[0] - 30, plato_c[1] + 50)), color=AZUL, cue="frío", delay=0.5, capa=8),
            T("?", (880, 700), tam=230, color=ROJO, cue="respuesta"),
            S(ell(880, 1480, 80, 45), "#ffffff", cue="siquiera", capa=8),
            L([ell(880, 1480, 80, 45), *circulo(880, 1480, 20), np.array([(800, 1540), (960, 1420)])],
              cue="siquiera", capa=9),
        ],
    )

    # ------------------------------------------------------------ 2 · magnetrón
    fins = []
    for i in range(7):
        fins += disco(540, 790 + i * 36, 185, 58, 10, COBRE, capa=10 - i, borde=True)
    radio = Iso(235, 1390, esc=1.0)
    rfr = radio.frente(0, 0, 0, 190, 80, 120)
    e2 = Escena(
        "Dentro, escondido detrás del panel, hay una pieza llamada magnetrón. "
        "Es la que fabrica las microondas: ondas invisibles, parecidas a las de la radio o el wifi.",
        [
            sombra(560, 1085, 230, 45, cue="Dentro"),
            *cilindro(540, 770, 105, 33, 290, "#a7adb3", cue="Dentro", capa=0),
            *[setattr(f, "cue", "Dentro") or f for f in fins],
            *cilindro(540, 700, 34, 11, 80, "#ced4da", capa=20),
            *esfera(540, 694, 30, AMARILLO, capa=21),
            T("MAGNETRÓN", (540, 1210), tam=120, color=ROJO, cue="magnetrón"),
            E(flecha((540, 1145), (540, 1095)), color=ROJO, capa=30),
            E(onda((590, 660), (970, 500), amp=16, lo=70) + onda((490, 660), (110, 500), amp=16, lo=70)
              + onda((600, 620), (900, 390), amp=12, lo=60) + onda((480, 620), (180, 390), amp=12, lo=60),
              cue="ondas", color=ROJO, ancho=6, vel=2600, capa=30),
            sombra(315, 1540, 150, 22, cue="radio"),
            *radio.caja(0, 0, 0, 190, 80, 120, "#e76f51", cue="radio"),
            S(rfr(circulo(55, 60, 38))[0], ("radial", tuple(rfr([np.array([(48.0, 52.0)])])[0][0]), 45,
                                           ["#6c757d", "#212529"]), capa=2),
            L(rfr(circulo(55, 60, 38) + linea((115, 35), (170, 35)) + linea((115, 60), (170, 60))
                  + linea((115, 85), (170, 85))), capa=3),
            L([np.array([radio.p(170, 20, 120), radio.p(195, 20, 175)])], capa=3),
            L(arco(800, 1500, 45, 225, 315) + arco(800, 1500, 90, 225, 315) + arco(800, 1500, 135, 225, 315),
              cue="wifi", color=AZUL, ancho=10, capa=3),
            *esfera(800, 1500, 14, AZUL, cue="wifi", capa=3, borde=False),
        ],
        camara=[(0.0, 540, 860, 1.22), ("ondas", 540, 1000, 1.0)],
    )

    # ------------------------------------------------------------ 3 · interior y agua
    w3, d3, h3 = 600, 420, 360
    i3 = Iso(462, 860)
    P = i3.p
    suelo = i3.pts([(0, 0, 0), (w3, 0, 0), (w3, d3, 0), (0, d3, 0)])
    fondo = i3.pts([(0, 0, 0), (w3, 0, 0), (w3, 0, h3), (0, 0, h3)])
    izq = i3.pts([(0, 0, 0), (0, 0, h3), (0, d3, h3), (0, d3, 0)])
    tt = P(w3 / 2, d3 / 2, 0)
    r_tt = 165
    rebote = [P(w3 - 110, 10, h3 - 20), P(0, 230, h3 * 0.7), P(w3 * 0.62, 0, h3 * 0.45), P(60, d3 * 0.6, 40)]
    ondas3 = []
    for a, b in zip(rebote, rebote[1:]):
        ondas3 += onda(a, b, amp=10, lo=46)
    bowl_top = tt[1] - 70
    cuenco = np.vstack([curva([(tt[0] - 115, bowl_top), (tt[0] - 95, bowl_top + 70), (tt[0], bowl_top + 92),
                               (tt[0] + 95, bowl_top + 70), (tt[0] + 115, bowl_top)])[0]])
    gota = curva([(540, 1330), (488, 1415), (473, 1468), (540, 1530), (607, 1468), (592, 1415), (540, 1330)])[0]
    e3 = Escena(
        "Las ondas rebotan en las paredes de metal y atraviesan la comida. Y ahí está el truco: el agua.",
        [
            S(suelo, ("lineal", tuple(suelo[0]), tuple(suelo[2]), ["#e9ecef", "#ced4da"]), capa=0),
            S(fondo, ("lineal", tuple(fondo[3]), tuple(fondo[1]), ["#dee2e6", "#bfc6cd"]), capa=0),
            S(izq, ("lineal", tuple(izq[1]), tuple(izq[3]), ["#a9b1b9", "#8a939c"]), capa=0),
            L([np.vstack([fondo, fondo[:1]]), np.array([P(0, 0, h3), P(0, d3, h3), P(0, d3, 0)]),
               np.array([P(0, d3, 0), P(w3, d3, 0), P(w3, 0, 0)])], vel=3600),
            *i3.caja(w3, 0, 0, 26, d3 + 26, 70, "#9aa0a6", capa=1),
            *i3.caja(0, d3, 0, w3, 26, 70, "#9aa0a6", capa=2),
            *i3.caja(w3 - 190, -80, h3 - 10, 140, 80, 70, COBRE, capa=1),
            *disco(tt[0], tt[1], r_tt * ISO_R[0], r_tt * ISO_R[1], 14, "#dbe9f4", capa=1),
            S(cuenco, ("lineal", (tt[0] - 115, 0), (tt[0] + 115, 0), ["#ffffff", "#dee2e6", "#868e96"]), capa=1),
            L([cuenco], capa=1),
            *comida(tt[0], bowl_top + 4, 105, 60, cue="comida", capa=1),
            L([ell(tt[0], bowl_top, 115, 26)], capa=1),
            E(ondas3 + flecha(rebote[-2], rebote[-1], cabeza=26)[1:], cue="rebotan", color=ROJO, ancho=6,
              vel=3000, capa=3),
            T("paredes de metal", (540, 450), tam=90, color="#555b61", cue="paredes"),
            sombra(548, 1545, 70, 14, cue="agua"),
            S(gota, ("radial", (515, 1430), 140, ["#cfe6ff", AZUL, "#1d4fbf"], [0, 0.55, 1]), cue="agua", capa=4),
            S(ell(515, 1440, 14, 26, rot=20), "#ffffff", cue="agua", alfa=190, capa=5),
            L([gota], cue="agua", capa=5, color="#1d3f8f"),
            T("¡agua!", (800, 1450), tam=110, color=AZUL, cue="agua", delay=0.4),
        ],
    )

    # ------------------------------------------------------------ 4 · moléculas
    giro = {"tipo": "rotar", "cue": "giran", "amp": 38, "freq": 2.2, "pivot": (540, 820)}
    big = (esfera(405, 885, 76, "#dee2e6", cue="molécula", capa=1, anim=giro)
           + esfera(675, 885, 76, "#dee2e6", cue="molécula", capa=1, anim=giro)
           + esfera(540, 765, 125, ROJO, cue="molécula", capa=2, anim=giro))
    pequeñas = []
    for i, (x, y) in enumerate([(250, 1520), (540, 1550), (830, 1520)]):
        a = {"tipo": "rotar", "cue": "giran", "amp": 45, "freq": 2.2, "fase": i * 1.3, "pivot": (x, y + 12)}
        pequeñas += [sombra(x, y + 85, 70, 12, cue="giran")]
        pequeñas += esfera(x - 46, y + 38, 27, "#dee2e6", cue="giran", capa=1, anim=a)
        pequeñas += esfera(x + 46, y + 38, 27, "#dee2e6", cue="giran", capa=1, anim=a)
        pequeñas += esfera(x, y, 44, ROJO, cue="giran", capa=2, anim=a)
    e4 = Escena(
        "Cada molécula de agua es como un pequeño imán, con un lado positivo y otro negativo. "
        "Las microondas cambian de dirección unos dos mil cuatrocientos millones de veces por segundo, "
        "y las moléculas giran sin parar intentando seguirlas.",
        [sombra(540, 1010, 230, 32, cue="molécula")] + big + [
            E(curva([(850, 470), (850, 560), (895, 605), (940, 560), (940, 470)]), cue="imán", ancho=30,
              color="#868e96", temb=0.6, capa=3),
            E(curva([(850, 470), (850, 560), (895, 605), (940, 560), (940, 470)]), cue="imán", ancho=12,
              color="#ced4da", temb=0.6, capa=4),
            E(linea((850, 468), (850, 500)), ancho=32, color=ROJO, temb=0, capa=5),
            E(linea((940, 468), (940, 500)), ancho=32, color=AZUL, temb=0, capa=5),
            E(linea((500, 765), (580, 765)), cue="negativo", color="#ffffff", ancho=13, anim=giro, capa=6),
            E(linea((370, 900), (410, 900)) + linea((390, 880), (390, 920))
              + linea((670, 900), (710, 900)) + linea((690, 880), (690, 920)),
              cue="positivo", ancho=10, anim=giro, capa=6),
            E(flecha((290, 1120), (790, 1120), doble=True), cue="cambian", color=ROJO, ancho=8, capa=6),
            T("2.400.000.000", (540, 1245), tam=120, color=ROJO, cue="millones"),
            T("veces por segundo", (540, 1345), tam=72, cue="segundo"),
        ] + pequeñas,
    )

    # ------------------------------------------------------------ 5 · fricción = calor
    mol5 = []
    for i, (x, y) in enumerate([(320, 690), (540, 610), (760, 690), (430, 850), (650, 850)]):
        a = {"tipo": "vibrar", "cue": "Tanto", "amp": 11, "freq": 5, "fase": i * 1.7}
        mol5 += esfera(x - 50, y + 40, 30, "#dee2e6", capa=1, anim=a)
        mol5 += esfera(x + 50, y + 40, 30, "#dee2e6", capa=1, anim=a)
        mol5 += esfera(x, y, 48, ROJO, capa=2, anim=a)
    estrellas = []
    for x, y in [(430, 640), (650, 640), (540, 780), (320, 800), (760, 800)]:
        for ang in range(0, 360, 60):
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            estrellas += linea((x + 10 * c, y + 10 * s), (x + 30 * c, y + 30 * s))
    e5 = Escena(
        "Tanto giro y tanto choque entre ellas produce fricción. Y la fricción es calor. "
        "Por eso se calienta la comida.",
        mol5 + [
            E(estrellas, cue="choque", color=NARANJA, ancho=7, vel=2600, capa=5),
            T("¡FRICCIÓN!", (540, 1000), tam=125, color=ROJO, cue="fricción"),
            sombra(560, 1505, 90, 16, cue="calor"),
            *cilindro(540, 1090, 44, 14, 330, "#eef3f6", cue="calor", capa=1),
            S(rect(522, 1150, 36, 290, r=18)[0], ("lineal", (522, 0), (558, 0), ["#ff8a8a", ROJO, "#9d0208"]),
              cue="calor", delay=0.4, capa=2, aparicion="abajo_arriba"),
            *esfera(540, 1450, 64, ROJO, cue="calor", capa=3),
            S(rect(530, 1110, 8, 300, r=4)[0], "#ffffff", alfa=150, cue="calor", capa=4),
            L(linea((595, 1160), (620, 1160)) + linea((595, 1220), (620, 1220)) + linea((595, 1280), (620, 1280))
              + linea((595, 1340), (620, 1340)), capa=4, ancho=5),
            T("CALOR", (800, 1260), tam=115, color=ROJO, cue="calor", delay=0.6),
            *disco(240, 1400, 120, 34, 14, "#e7f5ff", cue="comida", capa=1),
            *comida(240, 1400, 90, 60, cue="comida", capa=2),
            *vapor(240, 1310, capa=3, cue="comida"),
        ],
    )

    # ------------------------------------------------------------ 6 · el plato
    ondas6 = []
    for x in (300, 540, 780):
        ondas6 += onda((x, 560), (x, 1300), amp=14, lo=62)
    e6 = Escena(
        "El plato casi no tiene agua, así que las ondas lo atraviesan sin agitarlo. "
        "Si se calienta, es por el contacto con la comida caliente.",
        [
            sombra(560, 1160, 420, 50, cue="plato"),
            *disco(540, 1060, 400, 95, 30, "#d0ebff", cue="plato", capa=1),
            S(ell(540, 1062, 270, 62), ("radial", (500, 1040), 300, ["#f1f8ff", "#b9dcfa"]), cue="plato", capa=2),
            L([ell(540, 1062, 270, 62)], cue="plato", capa=2),
            T("casi sin agua", (540, 1430), tam=90, color=AZUL, cue="agua"),
            E(flecha((660, 1370), (640, 1190)), color=AZUL, capa=9),
            E(ondas6, cue="ondas", color=ROJO, ancho=6, vel=2800, alfa=210, capa=8),
            S(ell(540, 1068, 175, 34), ROJO, cue="caliente", alfa=110, blur=14, capa=3),
            *comida(540, 1062, 140, 95, cue="calienta", capa=4),
            *vapor(540, 940, n=3, sep=60, capa=5, cue="calienta"),
            E(flecha((470, 1015), (470, 1100), cabeza=20) + flecha((540, 1010), (540, 1105), cabeza=20)
              + flecha((610, 1015), (610, 1100), cabeza=20), cue="contacto", color="#c1121f", ancho=7, capa=9),
        ],
    )

    # ------------------------------------------------------------ 7 · plato giratorio
    rx7, ry7 = 300 * ISO_R[0], 300 * ISO_R[1]
    orb = {"tipo": "orbita", "cue": "Girando", "rx": 200 * ISO_R[0], "ry": 200 * ISO_R[1], "vel": 75, "fase": 90}
    ip = Iso(540 - 0, 1000 + 200 * ISO_R[1] - 20)
    pieza = ip.caja(-45, -35, 0, 90, 70, 45, NARANJA, cue="Girando", capa=6, anim=orb)
    ang = np.radians(np.arange(-150, 160, 10))
    arco7 = [(540 + (rx7 + 70) * math.cos(a), 1000 + 14 + (ry7 + 45) * math.sin(a)) for a in ang]
    e7 = Escena(
        "¿Y el plato que gira? Dentro hay zonas donde las ondas se suman y otras donde se anulan. "
        "Girando, la comida pasa por todas y se calienta más pareja.",
        [
            sombra(560, 1060, rx7 + 30, ry7 + 15, cue="plato"),
            *disco(540, 1000, rx7, ry7, 26, "#e3f2fd", cue="plato", capa=1),
            L([ell(540, 1000, rx7 - 35, ry7 - 20)], cue="plato", capa=2, color="#74a9d8"),
            S(ell(430, 930, 90, 52), ROJO, cue="zonas", alfa=150, blur=18, capa=3),
            S(ell(660, 1080, 90, 52), ROJO, cue="zonas", alfa=150, blur=18, capa=3),
            S(ell(670, 915, 80, 46), AZUL, cue="zonas", delay=0.3, alfa=130, blur=18, capa=3),
            S(ell(410, 1075, 80, 46), AZUL, cue="zonas", delay=0.3, alfa=130, blur=18, capa=3),
            T("caliente", (290, 1440), tam=90, color=ROJO, cue="suman"),
            T("fría", (790, 1440), tam=90, color=AZUL, cue="anulan"),
            *pieza,
            E(flecha_curva(arco7), color=ROJO, ancho=8, cue="pasa", capa=9),
        ],
    )

    # ------------------------------------------------------------ 8 · invento por accidente
    cuerpo = np.vstack([curva([(150, 1330), (175, 1060), (250, 975), (330, 960), (410, 975),
                               (485, 1060), (510, 1330)])[0]])
    pelo = np.vstack([arco(330, 800, 92, 180, 360)[0], [(422, 790), (400, 760), (330, 745), (260, 760), (238, 790)]])
    bolsillo = rect(370, 1060, 80, 70, r=6)[0]
    radar = Iso(0, 0)
    e8 = Escena(
        "Lo más curioso: se inventó por accidente. En mil novecientos cuarenta y cinco, "
        "el ingeniero Percy Spencer trabajaba con un radar y notó que la chocolatina de su bolsillo se había derretido.",
        [
            T("¡POR ACCIDENTE!", (540, 590), tam=110, color=ROJO, cue="accidente"),
            T("1945", (540, 465), tam=150, cue="cuarenta"),
            S(cuerpo, ("lineal", (150, 0), (510, 0), ["#ffffff", "#e9ecef", "#adb5bd"]), capa=1),
            L([cuerpo, np.array([(290, 965), (330, 1060), (370, 965)])], capa=1),
            *cilindro(330, 885, 38, 12, 80, PIEL, capa=0, borde=False),
            *esfera(330, 820, 92, PIEL, capa=3),
            S(pelo, ("lineal", (330, 720), (330, 800), ["#6c584c", "#3d2b1f"]), capa=4),
            L(circulo(298, 822, 24) + circulo(362, 822, 24) + linea((322, 822), (338, 822))
              + arco(330, 850, 32, 25, 155), capa=5),
            S(rect(372, 1010, 46, 80, r=4)[0], ("lineal", (372, 0), (418, 0), ["#8d5a2b", MARRON, "#3e2410"]),
              cue="chocolatina", capa=2),
            L(rect(372, 1010, 46, 80, r=4), cue="chocolatina", capa=2, ancho=5),
            S(bolsillo, ("lineal", (0, 1060), (0, 1130), ["#ffffff", "#dee2e6"]), cue="chocolatina", capa=3),
            L([bolsillo], cue="chocolatina", capa=3, ancho=5),
            S(np.vstack([curva([(378, 1060), (381, 1100), (385, 1118), (392, 1100), (396, 1060)])[0]]), MARRON,
              cue="derretido", capa=4, aparicion="abajo_arriba"),
            S(np.vstack([curva([(410, 1060), (413, 1112), (418, 1140), (425, 1112), (428, 1060)])[0]]), MARRON,
              cue="derretido", delay=0.3, capa=4, aparicion="abajo_arriba"),
            T("Percy Spencer", (330, 1420), tam=85, cue="Percy"),
            sombra(810, 1335, 120, 20, cue="radar"),
            *cilindro(810, 1080, 16, 6, 240, "#868e96", cue="radar", capa=1, borde=False),
            *disco(810, 1310, 100, 26, 16, "#6c757d", cue="radar", capa=2),
            S(ell(780, 930, 150, 72, rot=-35), ("radial", (760, 950), 170, ["#495057", "#adb5bd", "#e9ecef"]),
              cue="radar", capa=3),
            L([ell(780, 930, 150, 72, rot=-35), np.array([(780, 930), (850, 845)])], cue="radar", capa=4),
            *esfera(855, 840, 14, ROJO, cue="radar", capa=5, borde=False),
            E(arco(855, 840, 45, -80, 0) + arco(855, 840, 80, -80, 0) + arco(855, 840, 115, -80, 0),
              color=ROJO, ancho=6, cue="radar", delay=0.4, capa=6),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("chocolatina", 420, 1085, 1.9)],
    )

    # ------------------------------------------------------------ 9 · el primer microondas
    i9 = Iso(477, 1220)
    f9 = i9.frente(0, 0, 0, 230, 170, 690)
    e9 = Escena(
        "El primer microondas medía casi dos metros y pesaba más de trescientos kilos.",
        [
            sombra(205, 1425, 80, 14),
            S(rect(160, 1150, 38, 270, r=16)[0], ("lineal", (160, 0), (198, 0), ["#4361ee", "#1d3557"]), capa=1),
            S(rect(204, 1150, 38, 270, r=16)[0], ("lineal", (204, 0), (242, 0), ["#4361ee", "#1d3557"]), capa=1),
            S(rect(120, 860, 32, 230, r=16)[0], ("lineal", (120, 0), (152, 0), ["#ffb4a2", "#e5989b"]), capa=1),
            S(rect(250, 860, 32, 230, r=16)[0], ("lineal", (250, 0), (282, 0), ["#ffb4a2", "#e5989b"]), capa=1),
            S(rect(148, 850, 106, 320, r=30)[0], ("lineal", (148, 0), (254, 0), ["#ffb4a2", "#e5989b", "#b5838d"]),
              capa=2),
            *esfera(201, 790, 55, PIEL, capa=3),
            L(rect(148, 850, 106, 320, r=30) + rect(160, 1150, 38, 270, r=16) + rect(204, 1150, 38, 270, r=16)
              + rect(120, 860, 32, 230, r=16) + rect(250, 860, 32, 230, r=16), capa=3, vel=3200),
            S(i9.pts([(-20, -20, 0), (270, -20, 0), (270, 230, 0), (-20, 230, 0)]), "#000000", alfa=55, blur=25,
              capa=-5, cue="microondas"),
            *i9.caja(0, 0, 0, 230, 170, 690, "#b8bec4", cue="microondas"),
            S(f9(rect(18, 30, 194, 300, r=8))[0], ("lineal", (0, 700), (0, 1100), ["#9aa1a8", "#7d858d"]), capa=2),
            L(f9(rect(18, 30, 194, 300, r=8) + circulo(50, 365, 12) + circulo(180, 365, 12))
              + sum([f9(linea((30, v), (200, v))) for v in range(420, 660, 36)], []), capa=3, vel=3000),
            E(flecha((730, 640), (730, 1335), cabeza=28, doble=True), cue="dos", color=ROJO, ancho=6, capa=5),
            T("1,8 m", (850, 990), tam=85, color=ROJO, cue="metros"),
            T("340 kg", (800, 470), tam=135, color=ROJO, cue="trescientos"),
        ],
    )

    # ------------------------------------------------------------ 10 · pregunta final
    tenedor = []
    for x in (372, 402, 432, 462):
        tenedor.append(rect(x - 7, 690, 14, 175, r=7)[0])
    base_t = np.vstack([curva([(360, 850), (372, 905), (417, 928), (462, 905), (474, 850)])[0]])
    mango = rect(402, 915, 30, 390, r=15)[0]
    burbuja = ell(600, 1370, 280, 125)
    cola = np.array([(450, 1455), (380, 1565), (540, 1480)])
    e10 = Escena(
        "¿Sabías por qué no se puede meter metal en el microondas? Escríbelo en los comentarios.",
        [
            sombra(440, 1340, 90, 14),
            S(tenedor + [base_t, mango], ("lineal", (360, 0), (475, 0), ["#f8f9fa", "#ced4da", "#6c757d"]), capa=1),
            L(tenedor + [base_t, mango], capa=2, vel=2800),
            E(linea((520, 690), (575, 745), (545, 758), (610, 825)) + linea((320, 690), (270, 740), (300, 752), (240, 815)),
              cue="metal", color=AMARILLO, ancho=11, capa=3),
            T("?", (790, 930), tam=280, color=ROJO, cue="microondas"),
            S(burbuja, "#000000", alfa=45, blur=20, capa=-1, cue="Escríbelo"),
            S([burbuja, cola], "#ffffff", cue="Escríbelo", capa=4),
            L([burbuja, cola], cue="Escríbelo", capa=5),
            T("¡Comenta!", (600, 1385), tam=110, color=ROJO, cue="comentarios"),
        ],
    )
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]
