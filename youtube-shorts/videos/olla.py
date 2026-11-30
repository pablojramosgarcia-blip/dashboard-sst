"""¿Por qué la olla a presión cocina tan rápido?"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VOZ, cta, ell, llama, metadatos, pregunta, reloj, termometro,
                          vapor)

SLUG = "006-olla-presion"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué la olla a presión cocina TAN rápido? 🍲⚡",
    "En una olla normal el agua no pasa de 100 °C. En la olla a presión, el vapor atrapado sube la presión "
    "y el agua hierve a unos 120 °C: la comida se cocina en mucho menos tiempo. Y en La Paz, el agua hierve "
    "a menos de 90 °C. 🏔️\n\n¿Qué cocinas tú en la olla a presión? Te leo 👇",
    ["olla a presión", "olla exprés", "cocina", "cómo funciona", "física"],
    "¿Por qué la olla a presión cocina TAN rápido? 🍲⚡ El secreto: el agua hierve a 120 °C 🔥 👇",
)
ACERO = "#ced4da"


def fogon(cx, base, cue=None):
    els = [sombra(cx + 10, base + 30, 230, 30, cue=cue)]
    els += disco(cx, base, 210, 50, 22, "#343a40", cue=cue, capa=0)
    for dx in (-90, 0, 90):
        els += llama(cx + dx, base - 8, tam=0.75, cue=cue, capa=2)
    return els


def olla_exterior(cx, top, rx=230, ry=62, h=300, cue=None, valvula_cue=None):
    els = []
    els.append(S(rect(cx + rx - 15, top - 18, 260, 40, r=20)[0], ("lineal", (0, top - 18), (0, top + 22),
                                                                  ["#495057", "#111111"]), cue=cue, capa=1))
    els.append(S(rect(cx - rx - 95, top + 12, 110, 34, r=17)[0], ("lineal", (0, top + 12), (0, top + 46),
                                                                  ["#495057", "#111111"]), cue=cue, capa=1))
    els += cilindro(cx, top, rx, ry, h, ACERO, cue=cue, capa=2)
    els += disco(cx, top - 14, rx * 1.05, ry * 1.05, 16, "#adb5bd", cue=cue, capa=3)
    els.append(S(ell(cx, top - 16, rx * 0.75, ry * 0.7), ("radial", (cx - 60, top - 40), rx, ["#f8f9fa", "#adb5bd"]),
                 cue=cue, capa=4))
    els += cilindro(cx, top - 70, 24, 8, 55, "#495057", cue=valvula_cue or cue, capa=5)
    els += esfera(cx, top - 82, 22, "#212529", cue=valvula_cue or cue, capa=6)
    return els


def escenas():
    # 1 · gancho
    e1 = Escena(
        "¿Por qué la olla a presión cocina tan rápido? El secreto es que consigue que el agua hierva "
        "a más de cien grados.",
        fogon(540, 1300) + olla_exterior(540, 930) + [
            *vapor(540, 830, n=3, sep=30, alto=150, cue="secreto"),
            T("¡+100 °C!", (540, 590), tam=150, color=ROJO, cue="grados"),
        ],
    )

    # 2 · olla normal: no pasa de 100 °C
    burbujas = []
    for x, y in [(420, 925), (500, 940), (580, 920), (650, 935), (470, 950), (610, 948)]:
        burbujas += circulo(x, y, 10)
    e2 = Escena(
        "En una olla normal, el agua hierve a cien grados. Por mucho que subas el fuego, no pasa de ahí: "
        "la energía extra solo hace más vapor.",
        fogon(460, 1300) + [
            *cilindro(460, 920, 220, 60, 290, ACERO, capa=2),
            S(ell(460, 945, 195, 50), ("radial", (420, 930), 220, ["#bde0fe", "#4ea8de"]), capa=3),
            E(burbujas, color="#ffffff", ancho=4, cue="hierve", capa=4),
            *vapor(460, 860, n=3, sep=60, alto=170, cue="hierve"),
            *termometro(900, 640, 520, 0.62, cue="cien", capa=5),
            T("100 °C", (900, 560), tam=95, color=ROJO, cue="cien"),
            T("¡no pasa de ahí!", (540, 1520), tam=88, color=ROJO, cue="pasa"),
            *vapor(460, 690, n=4, sep=55, alto=140, cue="vapor"),
        ],
    )

    # 3 · cierre hermético, el vapor se acumula
    tapa = curva([(235, 822), (330, 765), (540, 740), (750, 765), (845, 822)])[0]
    tapa_poly = np.vstack([tapa, [(845, 836), (235, 836)]])
    particulas_a, particulas_b = [], []
    rng = np.random.default_rng(4)
    for i in range(46):
        x, y = rng.uniform(310, 770), rng.uniform(870, 1130)
        a = {"tipo": "vibrar", "cue": "vapor", "amp": 7, "freq": 4 + rng.uniform(0, 3), "fase": rng.uniform(0, 6)}
        dest = particulas_a if i < 20 else particulas_b
        dest.append((x, y, a))

    def puntos(lista, cue):
        return [S(ell(x, y, 13, 13), ("radial", (x - 4, y - 4), 16, ["#ffffff", "#ced4da"]), cue=cue, capa=6, anim=a)
                for x, y, a in lista]
    e3 = Escena(
        "La olla a presión cierra herméticamente con una goma. El vapor no puede escapar, y se acumula dentro.",
        [
            S(rect(260, 830, 560, 520, r=30)[0], ("lineal", (260, 0), (820, 0), ["#adb5bd", "#f1f3f5", "#868e96"]),
              capa=1),
            S(rect(292, 836, 496, 482, r=16)[0], ("lineal", (0, 836), (0, 1318), ["#fff8f0", "#f1e3d3"]), capa=2),
            S(rect(292, 1150, 496, 168, r=16)[0], ("lineal", (0, 1150), (0, 1318), ["#a2d2ff", "#3a86ff"]), capa=3),
            *esfera(420, 1215, 50, "#e9c46a", capa=4), *esfera(560, 1230, 55, "#f4a261", capa=4),
            *esfera(680, 1210, 45, "#e9c46a", capa=4),
            L(rect(260, 830, 560, 520, r=30) + rect(292, 836, 496, 482, r=16), capa=5, vel=3200),
            S(tapa_poly, ("lineal", (0, 740), (0, 836), ["#e9ecef", "#868e96"]), capa=7),
            L([tapa, np.array([(235, 836), (845, 836)])], capa=8),
            S(rect(240, 822, 60, 22, r=10)[0], "#f77f00", cue="goma", capa=9),
            S(rect(780, 822, 60, 22, r=10)[0], "#f77f00", cue="goma", capa=9),
            E(flecha((180, 990), (255, 845), cabeza=24), color="#f77f00", ancho=6, cue="goma", capa=10),
            T("goma", (170, 1050), tam=80, color="#f77f00", cue="goma"),
            *puntos(particulas_a, "vapor"),
            E(flecha((540, 900), (540, 790), cabeza=22) + flecha((540, 790), (600, 880), cabeza=22),
              color=ROJO, ancho=6, cue="escapar", capa=10),
            *puntos(particulas_b, "acumula"),
        ],
    )

    # 4 · presión
    aguja = {"tipo": "giro_a", "cue": "presión", "ang": 110, "dur": 1.6, "pivot": (760, 690)}
    e4 = Escena(
        "Ese vapor aprieta todo: el aire, el agua y la comida. Y con más presión, al agua le cuesta más "
        "convertirse en vapor.",
        [
            E(flecha((380, 900), (380, 1100), cabeza=28) + flecha((540, 890), (540, 1110), cabeza=28)
              + flecha((700, 900), (700, 1100), cabeza=28), color=ROJO, ancho=9, cue="aprieta", capa=20),
            E(flecha((180, 1230), (285, 1230), cabeza=26) + flecha((900, 1230), (795, 1230), cabeza=26),
              color=ROJO, ancho=9, cue="comida", capa=20),
            *cilindro(760, 735, 16, 6, 30, "#495057", cue="presión", capa=11),
            *disco(760, 690, 80, 78, 14, "#495057", cue="presión", capa=12),
            S(ell(760, 690, 66, 64), ("radial", (740, 670), 80, ["#ffffff", "#e9ecef"]), cue="presión", capa=13),
            E(arco(760, 690, 52, 150, 240), color="#2a9d8f", ancho=10, cue="presión", capa=14),
            E(arco(760, 690, 52, 300, 390), color=ROJO, ancho=10, cue="presión", capa=14),
            E(linea((760, 690), (712, 718)), color="#212529", ancho=7, cue="presión", capa=15, anim=aguja),
            T("¡PRESIÓN!", (430, 640), tam=120, color=ROJO, cue="presión"),
        ],
        continuar=True,
    )

    # 5 · 120 °C, menos tiempo
    e5 = Escena(
        "Por eso hierve a unos ciento veinte grados. Y a esa temperatura, la comida se cocina en mucho menos tiempo.",
        [
            *termometro(300, 620, 640, 0.92, cue="hierve", capa=1),
            T("120 °C", (300, 540), tam=120, color=ROJO, cue="veinte"),
            *reloj(770, 980, 150, h=12, m=0, cue="temperatura",
                   anim_agujas={"tipo": "girar", "cue": "temperatura", "vel": 120, "pivot": (770, 980)}),
            T("¡mucho menos", (770, 1260), tam=85, color=AZUL, cue="menos"),
            T("tiempo!", (770, 1350), tam=85, color=AZUL, cue="menos"),
        ],
    )

    # 6 · válvula de seguridad
    chorro = []
    for k in range(4):
        chorro += curva([(540 + 8 * k, 760 - 30 * k), (520 + 20 * k, 690 - 40 * k), (560 + 10 * k, 620 - 50 * k),
                         (530 + 25 * k, 540 - 60 * k)])
    e6 = Escena(
        "¿Y esa válvula que silba? Es la de seguridad: deja salir el vapor que sobra, para que la presión "
        "no suba demasiado.",
        fogon(540, 1300) + olla_exterior(540, 930) + [
            E(chorro, color="#adb5bd", ancho=7, cue="silba", capa=10),
            T("¡fiuuu!", (790, 640), tam=110, color=AZUL, cue="silba"),
            T("válvula de", (250, 700), tam=80, color=ROJO, cue="seguridad"),
            T("seguridad", (250, 780), tam=80, color=ROJO, cue="seguridad"),
            E(flecha((330, 805), (505, 850), cabeza=24), color=ROJO, ancho=6, cue="seguridad", delay=0.4, capa=10),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("válvula", 540, 820, 1.5), ("presión", 540, 1000, 1.0)],
    )

    # 7 · La Paz
    def montaña(cx, base, ancho, alto, color, capa=0):
        izq = np.array([(cx - ancho, base), (cx, base - alto), (cx + ancho * 0.1, base)])
        der = np.array([(cx + ancho * 0.1, base), (cx, base - alto), (cx + ancho, base)])
        nieve = np.array([(cx - ancho * 0.25, base - alto * 0.75), (cx, base - alto), (cx + ancho * 0.25,
                                                                                         base - alto * 0.75),
                          (cx + ancho * 0.1, base - alto * 0.7), (cx, base - alto * 0.78),
                          (cx - ancho * 0.12, base - alto * 0.7)])
        return [
            S(izq, ("lineal", (cx - ancho, 0), (cx, 0), [luz(color, 0.25), color]), capa=capa),
            S(der, ("lineal", (cx, 0), (cx + ancho, 0), [luz(color, -0.25), luz(color, -0.45)]), capa=capa),
            S(nieve, "#ffffff", capa=capa),
            L([np.array([(cx - ancho, base), (cx, base - alto), (cx + ancho, base)])], vel=2600, capa=capa),
        ]
    casas = []
    for i, (x, y) in enumerate([(380, 1130), (430, 1110), (480, 1125), (530, 1100), (585, 1118), (630, 1100)]):
        casas.append(S(rect(x - 20, y - 30, 40, 30, r=3)[0], ["#e76f51", "#f4a261", "#e9c46a"][i % 3], capa=3,
                       cue="Paz"))
    e7 = Escena(
        "Dato curioso: en ciudades muy altas, como La Paz, en Bolivia, el agua hierve a menos de noventa grados. "
        "Por eso allí la olla a presión es casi imprescindible.",
        montaña(300, 1250, 300, 520, "#8d99ae") + montaña(700, 1250, 360, 680, "#6c757d", capa=1) + casas + [
            T("La Paz", (500, 1320), tam=95, cue="Paz"),
            T("3.600 m", (500, 1410), tam=75, color="#495057", cue="Bolivia"),
            *termometro(930, 760, 420, 0.45, cue="noventa", capa=5),
            T("< 90 °C", (900, 650), tam=85, color=ROJO, cue="noventa"),
            *olla_exterior(220, 1500, rx=90, ry=25, h=110, cue="imprescindible"),
        ],
    )

    # 8 · Denis Papin, 1679
    marco = rect(170, 640, 360, 460, r=20)[0]
    peluca = []
    for ang in range(150, 395, 22):
        c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        peluca += esfera(350 + 95 * c, 840 + 105 * s_ + (35 if s_ > 0.3 else 0), 38, "#e9ecef", capa=4, borde=False)
    e8 = Escena(
        "La inventó un físico francés, Denis Papin, en mil seiscientos setenta y nueve. "
        "La llamó: el digestor de vapor.",
        [
            S(marco, ("lineal", (170, 640), (530, 1100), ["#ffe066", "#d4a017", "#9c6f0a"]), cue="físico", capa=1),
            S(rect(195, 665, 310, 410, r=10)[0], ("radial", (350, 820), 280, ["#e9d8a6", "#bb9457"]), cue="físico",
              capa=2),
            L([marco, rect(195, 665, 310, 410, r=10)[0]], cue="físico", capa=2),
            S(np.vstack(curva([(215, 1075), (240, 990), (300, 950), (400, 950), (460, 990), (485, 1075)])),
              ("lineal", (215, 0), (485, 0), ["#3d5a80", "#1d3557"]), cue="Papin", capa=3),
            *peluca[:0],
            *[setattr(x, "cue", "Papin") or x for x in peluca],
            *esfera(350, 845, 70, "#f1c27d", cue="Papin", capa=5),
            L(arco(350, 860, 28, 30, 150) + circulo(325, 830, 6) + circulo(375, 830, 6), cue="Papin", capa=6),
            T("Denis Papin", (350, 1180), tam=90, cue="Papin"),
            T("1679", (780, 600), tam=150, color=ROJO, cue="setenta"),
            *cilindro(780, 870, 130, 36, 260, "#495057", cue="digestor", capa=2),
            E(elipse_banda(780, 940, 130, 36) + elipse_banda(780, 1060, 130, 36), color="#212529", ancho=8,
              cue="digestor", capa=4),
            *disco(780, 855, 140, 38, 18, "#343a40", cue="digestor", capa=5),
            *cilindro(780, 790, 18, 6, 50, "#6c757d", cue="digestor", capa=6),
            T("«digestor de vapor»", (720, 1300), tam=80, color="#7f5539", cue="vapor"),
        ],
    )

    e9 = pregunta("¿Tú usas olla a presión? ¿Qué es lo que más cocinas en ella? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, cta()]


def elipse_banda(cx, cy, rx, ry):
    a = np.radians(np.linspace(0, 180, 40))
    return [np.c_[cx + rx * np.cos(a), cy + ry * np.sin(a)]]
