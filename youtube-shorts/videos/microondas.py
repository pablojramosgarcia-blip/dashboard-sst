"""Curiosidad: ¿por qué el microondas calienta la comida y no el plato?"""
import math

from shapely.geometry import Polygon

from doodle import (E, R, T, Escena, arco, circulo, curva, elipse, flecha, flecha_curva,
                    linea, onda, poligono_de, rect)

SLUG = "002-microondas"
VOZ, VELOCIDAD = "em_alex", 1.05
YOUTUBE = {
    "titulo": "¿Por qué el microondas no calienta el plato? 🤯 #shorts",
    "descripcion": (
        "El microondas no calienta \"todo\": agita las moléculas de agua unos 2.400 millones de veces "
        "por segundo. Por eso la comida se calienta y el plato casi no.\n\n"
        "Además: por qué gira el plato y cómo se inventó por accidente en 1945.\n\n"
        "#curiosidades #ciencia #comofunciona #microondas #sabiasque"
    ),
    "etiquetas": ["curiosidades", "ciencia", "cómo funciona", "microondas", "sabías que", "física"],
    "categoria": "28",
    "privacidad": "private",
}

ROJO, AZUL, NARANJA = "#e63946", "#3a86ff", "#f4a261"
AMARILLO, GRIS, MARRON, COBRE = "#ffc300", "#9aa0a6", "#7f4f24", "#d08c60"
CELESTE = "#a2d2ff"


def molecula(cx, cy, r_o, r_h, cue, anim):
    """Molécula de agua: oxígeno (rojo, −) y dos hidrógenos (+)."""
    dx, dy = r_o * 1.08, r_o * 0.92
    return [
        E(circulo(cx, cy, r_o) + circulo(cx - dx, cy + dy, r_h) + circulo(cx + dx, cy + dy, r_h),
          cue=cue, anim=anim, ancho=6 if r_o < 60 else 7),
        R(circulo(cx, cy, r_o), ROJO, sep=max(10, r_o / 6), anim=anim),
        R(circulo(cx - dx, cy + dy, r_h), CELESTE, sep=max(9, r_h / 5), anim=anim),
        R(circulo(cx + dx, cy + dy, r_h), CELESTE, sep=max(9, r_h / 5), anim=anim),
    ]


def escenas():
    # 1 — Gancho
    cuerpo = rect(130, 720, 820, 520, r=40)
    ventana = rect(180, 780, 520, 400, r=26)
    comida1 = curva([(330, 1112), (360, 1050), (440, 1022), (520, 1050), (550, 1112)])
    e1 = Escena(
        "¿Por qué el microondas calienta la comida, pero el plato sale casi frío? "
        "La respuesta está en algo que ni siquiera puedes ver.",
        [
            E(cuerpo + linea((740, 745), (740, 1215)), vel=3600),
            E(ventana, vel=3000),
            E(rect(780, 790, 130, 64, r=10) + circulo(845, 960, 48) + linea((845, 960), (845, 925)), vel=2600),
            E(circulo(805, 1080, 22) + circulo(885, 1080, 22) + circulo(805, 1155, 22) + circulo(885, 1155, 22),
              vel=2600),
            E(linea((210, 1240), (210, 1272)) + linea((870, 1240), (870, 1272)), vel=2000),
            R(ventana, "#cfe8ef", sep=22, vel=6000),
            E(comida1 + linea((330, 1112), (550, 1112)), cue="comida"),
            R(poligono_de(comida1), NARANJA, sep=14),
            E(curva([(400, 1000), (385, 960), (410, 920), (395, 880)])
              + curva([(450, 990), (435, 950), (460, 910), (445, 870)])
              + curva([(500, 1000), (485, 960), (510, 920), (495, 880)]), color=GRIS, ancho=5),
            E(elipse(440, 1120, 190, 34), cue="plato", color=AZUL, ancho=8),
            T("¡frío!", (300, 1360), tam=100, color=AZUL, cue="frío"),
            E(flecha((330, 1300), (400, 1165)), color=AZUL, cue="frío", delay=0.5),
            T("?", (540, 545), tam=230, color=ROJO, cue="respuesta"),
            E(elipse(860, 560, 75, 42) + circulo(860, 560, 18) + linea((790, 620), (935, 500)),
              cue="siquiera", color=TINTA_OSC),
        ],
    )

    # 2 — El magnetrón
    cuerpo_m = rect(400, 760, 280, 240, r=18)
    aletas = []
    for y in range(788, 990, 34):
        aletas += linea((360, y), (720, y))
    e2 = Escena(
        "Dentro, escondido detrás del panel, hay una pieza llamada magnetrón. "
        "Es la que fabrica las microondas: ondas invisibles, parecidas a las de la radio o el wifi.",
        [
            E(cuerpo_m, cue="pieza"),
            R(cuerpo_m, COBRE, sep=16),
            E(aletas, vel=2600),
            E(rect(505, 682, 70, 78, r=8) + arco(540, 682, 35, 180, 360), vel=1800),
            T("MAGNETRÓN", (540, 1130), tam=120, color=ROJO, cue="magnetrón"),
            E(flecha((540, 1065), (540, 1015)), color=ROJO),
            E(onda((600, 650), (970, 500), amp=16, lo=70) + onda((480, 650), (110, 500), amp=16, lo=70)
              + onda((620, 610), (900, 380), amp=12, lo=60) + onda((460, 610), (180, 380), amp=12, lo=60),
              cue="ondas", color=ROJO, ancho=6, vel=2600),
            E(rect(140, 1330, 240, 150, r=18) + circulo(210, 1405, 42) + linea((290, 1370), (350, 1370))
              + linea((290, 1405), (350, 1405)) + linea((290, 1440), (350, 1440)) + linea((340, 1330), (395, 1240)),
              cue="radio", vel=2600),
            E(arco(800, 1470, 45, 225, 315) + arco(800, 1470, 90, 225, 315) + arco(800, 1470, 135, 225, 315)
              + circulo(800, 1470, 9), cue="wifi", color=AZUL, ancho=9, vel=2200),
        ],
        camara=[(0.0, 540, 860, 1.25), ("ondas", 540, 1000, 1.0)],
    )

    # 3 — La cavidad y el agua
    exterior = rect(120, 640, 840, 620, r=14)
    interior = rect(165, 685, 750, 530, r=6)
    paredes = poligono_de(exterior).difference(poligono_de(interior))
    comida3 = curva([(410, 1050), (450, 1000), (540, 985), (630, 1000), (670, 1050)])
    gota = curva([(540, 1300), (490, 1390), (475, 1450), (540, 1515), (605, 1450), (590, 1390), (540, 1300)])
    rebotes = [(870, 700), (180, 860), (900, 1010), (190, 1180)]
    ondas3 = []
    for a, b in zip(rebotes, rebotes[1:]):
        ondas3 += onda(a, b, amp=10, lo=48)
    e3 = Escena(
        "Las ondas rebotan en las paredes de metal y atraviesan la comida. Y ahí está el truco: el agua.",
        [
            E(exterior + interior, vel=3600),
            E(curva([(400, 1050), (420, 1130), (540, 1162), (660, 1130), (680, 1050)])
              + linea((392, 1050), (688, 1050)) + comida3, vel=2600),
            E(ondas3 + flecha((300, 1150), (190, 1180), cabeza=26)[1:], cue="rebotan", color=ROJO, ancho=6, vel=3000),
            R(paredes, GRIS, cue="paredes", sep=14),
            T("paredes de metal", (540, 570), tam=90, color="#555b61", cue="metal"),
            R(poligono_de(comida3), NARANJA, cue="comida", sep=14),
            E(gota, cue="agua", color=AZUL, ancho=8),
            R(poligono_de(gota), AZUL, sep=14, alfa=170),
            T("¡agua!", (780, 1420), tam=110, color=AZUL),
        ],
    )

    # 4 — Moléculas de agua
    giro = {"tipo": "rotar", "cue": "giran", "amp": 38, "freq": 2.2, "pivot": (540, 830)}
    big = molecula(540, 770, 120, 72, "molécula", giro)
    signos = [
        E(linea((500, 770), (580, 770)), cue="negativo", color="#ffffff", ancho=11, anim=giro),
        E(linea((410 - 25, 880), (410 + 25, 880)) + linea((410, 855), (410, 905))
          + linea((670 - 25, 880), (670 + 25, 880)) + linea((670, 855), (670, 905)),
          cue="positivo", ancho=9, anim=giro),
    ]
    imán = [
        E(curva([(845, 470), (845, 560), (890, 605), (935, 560), (935, 470)]), cue="imán", ancho=26, color=GRIS, temb=0.8),
        E(linea((845, 470), (845, 500)), ancho=28, color=ROJO, temb=0),
        E(linea((935, 470), (935, 500)), ancho=28, color=AZUL, temb=0),
    ]
    pequeñas = []
    for i, (x, y) in enumerate([(250, 1530), (540, 1560), (830, 1530)]):
        a = {"tipo": "rotar", "cue": "giran", "amp": 45, "freq": 2.2, "fase": i * 1.3, "pivot": (x, y + 15)}
        pequeñas += molecula(x, y, 42, 26, "giran" if i == 0 else None, a)
    e4 = Escena(
        "Cada molécula de agua es como un pequeño imán, con un lado positivo y otro negativo. "
        "Las microondas cambian de dirección unos dos mil cuatrocientos millones de veces por segundo, "
        "y las moléculas giran sin parar intentando seguirlas.",
        big + imán + signos + [
            E(flecha((290, 1110), (790, 1110), doble=True), cue="cambian", color=ROJO, ancho=8),
            T("2.400.000.000", (540, 1240), tam=120, color=ROJO, cue="millones"),
            T("veces por segundo", (540, 1340), tam=72, cue="segundo"),
        ] + pequeñas,
    )

    # 5 — Fricción = calor
    posiciones = [(330, 690), (540, 610), (750, 690), (430, 850), (650, 850)]
    mol5 = []
    for i, (x, y) in enumerate(posiciones):
        a = {"tipo": "vibrar", "cue": "Tanto", "amp": 11, "freq": 5, "fase": i * 1.7}
        mol5 += molecula(x, y, 48, 29, None, a)
    estrellas = []
    for x, y in [(437, 640), (645, 640), (540, 790), (330, 800), (750, 800)]:
        for ang in range(0, 360, 60):
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            estrellas += linea((x + 10 * c, y + 10 * s), (x + 30 * c, y + 30 * s))
    tubo = rect(500, 1080, 80, 330, r=40)
    interior_t = poligono_de(rect(518, 1130, 44, 300, r=22)).union(poligono_de(circulo(540, 1440, 50)))
    e5 = Escena(
        "Tanto giro y tanto choque entre ellas produce fricción. Y la fricción es calor. "
        "Por eso se calienta la comida.",
        mol5 + [
            E(estrellas, cue="choque", color=NARANJA, ancho=6, vel=2600),
            T("¡FRICCIÓN!", (540, 990), tam=125, color=ROJO, cue="fricción"),
            E(tubo + circulo(540, 1440, 62), cue="calor", vel=2400),
            E(linea((590, 1150), (615, 1150)) + linea((590, 1210), (615, 1210)) + linea((590, 1270), (615, 1270))
              + linea((590, 1330), (615, 1330)), ancho=5, vel=2000),
            R(interior_t, ROJO, sep=12, angulo=0, orden="abajo_arriba", vel=1500, alfa=200),
            T("CALOR", (790, 1260), tam=115, color=ROJO, cue="calor", delay=0.6),
            E(curva([(170, 1410), (190, 1470), (260, 1490), (330, 1470), (350, 1410)]) + linea((160, 1410), (360, 1410))
              + curva([(220, 1380), (210, 1350), (230, 1320)]) + curva([(290, 1380), (280, 1350), (300, 1320)]),
              cue="comida", vel=2600),
        ],
    )

    # 6 — El plato
    borde = elipse(540, 1080, 380, 50)
    fondo_plato = curva([(160, 1080), (220, 1150), (540, 1178), (860, 1150), (920, 1080)])
    forma_plato = poligono_de(borde).union(Polygon(fondo_plato[0]).buffer(0))
    comida6 = curva([(410, 1072), (445, 1005), (540, 980), (635, 1005), (670, 1072)])
    ondas6 = []
    for x in (300, 540, 780):
        ondas6 += onda((x, 560), (x, 1290), amp=14, lo=62)
    e6 = Escena(
        "El plato casi no tiene agua, así que las ondas lo atraviesan sin agitarlo. "
        "Si se calienta, es por el contacto con la comida caliente.",
        [
            E(borde + fondo_plato, cue="plato", vel=2600),
            R(forma_plato, CELESTE, sep=18),
            T("casi sin agua", (540, 1400), tam=90, color=AZUL, cue="agua"),
            E(flecha((660, 1345), (640, 1190)), color=AZUL),
            E(ondas6, cue="ondas", color=ROJO, ancho=6, vel=2800, alfa=210),
            E(comida6, cue="calienta"),
            R(poligono_de(comida6), NARANJA, sep=13),
            E(flecha((470, 1040), (470, 1120), cabeza=20) + flecha((540, 1040), (540, 1125), cabeza=20)
              + flecha((610, 1040), (610, 1120), cabeza=20), cue="contacto", color=ROJO, ancho=6),
            R(elipse(540, 1120, 170, 28), ROJO, cue="caliente", sep=10, alfa=120),
        ],
    )

    # 7 — El plato giratorio
    giro_plato = {"tipo": "girar", "cue": "Girando", "vel": 80, "pivot": (540, 1000)}
    trozo = rect(480, 720, 120, 85, r=16)
    e7 = Escena(
        "¿Y el plato que gira? Dentro hay zonas donde las ondas se suman y otras donde se anulan. "
        "Girando, la comida pasa por todas y se calienta más pareja.",
        [
            E(circulo(540, 1000, 330) + circulo(540, 1000, 298), cue="plato", vel=3000),
            R(circulo(410, 860, 70), ROJO, cue="zonas", sep=12, alfa=130),
            R(circulo(700, 1130, 70), ROJO, sep=12, alfa=130),
            R(circulo(690, 840, 60), AZUL, sep=12, alfa=110),
            R(circulo(400, 1150, 60), AZUL, sep=12, alfa=110),
            T("caliente", (290, 1440), tam=90, color=ROJO, cue="suman"),
            T("fría", (790, 1440), tam=90, color=AZUL, cue="anulan"),
            E(trozo, cue="Girando", anim=giro_plato),
            R(trozo, NARANJA, sep=12, anim=giro_plato),
            E(flecha_curva([(540 + 395 * math.cos(math.radians(a)),
                             1000 + 395 * math.sin(math.radians(a)))
                            for a in range(-120, 150, 15)]), color=ROJO, ancho=8, cue="pasa"),
        ],
    )

    # 8 — Invento por accidente
    persona = (circulo(330, 820, 75) + circulo(300, 812, 20) + circulo(362, 812, 20) + linea((320, 812), (342, 812))
               + arco(330, 838, 30, 25, 155) + linea((330, 895), (330, 1220))
               + linea((330, 985), (215, 1110)) + linea((330, 985), (445, 1080))
               + linea((330, 1220), (250, 1420)) + linea((330, 1220), (410, 1420)))
    chocolate = rect(362, 960, 40, 62, r=4)
    e8 = Escena(
        "Lo más curioso: se inventó por accidente. En mil novecientos cuarenta y cinco, "
        "el ingeniero Percy Spencer trabajaba con un radar y notó que la chocolatina de su bolsillo se había derretido.",
        [
            T("¡POR ACCIDENTE!", (540, 600), tam=110, color=ROJO, cue="accidente"),
            E(persona, vel=2000),
            T("Percy Spencer", (330, 1510), tam=85, cue="Percy"),
            E(curva([(680, 770), (700, 880), (790, 960), (910, 985)]) + linea((680, 770), (910, 985))
              + linea((795, 875), (862, 805)) + circulo(866, 800, 13)
              + linea((790, 965), (800, 1150)) + linea((735, 1150), (865, 1150)), cue="radar", vel=2600),
            E(arco(866, 800, 45, -80, 0) + arco(866, 800, 80, -80, 0) + arco(866, 800, 115, -80, 0),
              color=ROJO, ancho=6),
            E(rect(345, 1010, 75, 62, r=6), cue="chocolatina", ancho=6),
            E(chocolate, ancho=5),
            R(chocolate, MARRON, sep=9, alfa=220),
            E(curva([(372, 1070), (370, 1095), (374, 1120)]) + curva([(398, 1070), (400, 1105), (397, 1140)])
              + circulo(374, 1135, 7) + circulo(397, 1155, 8), cue="derretido", color=MARRON, ancho=9),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("chocolatina", 400, 1040, 2.0)],
    )
    # el "1945" aparece cuando se dice el año
    e8.elementos.insert(1, T("1945", (540, 470), tam=150, color=TINTA_OSC, cue="cuarenta"))

    # 9 — El primer microondas
    armario = rect(380, 720, 300, 700, r=10)
    rejillas = []
    for y in range(1120, 1380, 40):
        rejillas += linea((415, y), (645, y))
    e9 = Escena(
        "El primer microondas medía casi dos metros y pesaba más de trescientos kilos.",
        [
            E(circulo(200, 800, 60) + linea((200, 860), (200, 1180)) + linea((200, 950), (120, 1080))
              + linea((200, 950), (280, 1080)) + linea((200, 1180), (140, 1420)) + linea((200, 1180), (260, 1420)),
              vel=3200),
            E(armario + rect(410, 760, 240, 300, r=8), cue="microondas", vel=3200),
            E(rejillas + circulo(450, 1095, 9) + circulo(610, 1095, 9), vel=3000),
            R(armario, GRIS, sep=20, alfa=110, vel=6000),
            E(flecha((750, 720), (750, 1420), cabeza=28, doble=True), cue="dos", color=ROJO, ancho=6),
            T("1,8 m", (865, 1080), tam=85, color=ROJO, cue="metros"),
            T("340 kg", (540, 560), tam=160, color=ROJO, cue="trescientos"),
        ],
    )

    # 10 — Pregunta final
    púas = []
    for x in (375, 405, 435, 465):
        púas += linea((x, 700), (x, 860))
    e10 = Escena(
        "¿Sabías por qué no se puede meter metal en el microondas? Escríbelo en los comentarios.",
        [
            E(púas + curva([(375, 860), (385, 905), (420, 920), (455, 905), (465, 860)])
              + rect(405, 920, 30, 380, r=14), vel=2600),
            E(linea((520, 690), (575, 745), (545, 758), (610, 825)) + linea((320, 690), (270, 740), (300, 752), (240, 815)),
              cue="metal", color=AMARILLO, ancho=10),
            T("?", (780, 920), tam=280, color=ROJO, cue="microondas"),
            E(elipse(600, 1360, 280, 125) + linea((440, 1460), (380, 1560), (520, 1478)), cue="Escríbelo", vel=2600),
            T("¡Comenta!", (600, 1375), tam=110, color=ROJO, cue="comentarios"),
        ],
    )
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10]


TINTA_OSC = "#26262c"
