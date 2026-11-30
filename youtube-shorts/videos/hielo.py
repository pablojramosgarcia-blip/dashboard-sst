"""¿Por qué flota el hielo? (y por qué eso salva a los peces)"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "024-hielo-flota"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué el hielo FLOTA? 🧊 (y salva a los peces)",
    "Casi todo pesa más al congelarse… menos el agua: sus moléculas forman hexágonos con huecos y el hielo ocupa "
    "un 9% más. Por eso flota, revientan las botellas en el congelador y los lagos se congelan por arriba. 🐟\n\n"
    "¿Te ha explotado una botella en el congelador? Te leo 👇",
    ["hielo", "agua", "ciencia", "física", "curiosidades"],
    "¿Por qué el hielo FLOTA? 🧊 Si no lo hiciera, no habría peces 🐟 👇",
)
HIELO = "#caf0f8"


def vaso(cx, base, liquido, nivel=0.7, alto=420, ancho=240, cue=None, capa=0):
    x0, x1 = cx - ancho / 2, cx + ancho / 2
    cuerpo = np.array([(x0, base - alto), (x1, base - alto), (x1 - 20, base), (x0 + 20, base)])
    y_liq = base - alto * nivel
    liq = np.array([(x0 + 6, y_liq), (x1 - 6, y_liq), (x1 - 22, base - 6), (x0 + 22, base - 6)])
    return [
        S(ell(cx + 10, base + 8, ancho * 0.6, 18), "#000000", alfa=40, blur=12, cue=cue, capa=capa - 1),
        S(liq, ("lineal", (0, y_liq), (0, base), [luz(liquido, 0.25), luz(liquido, -0.2)]), cue=cue, capa=capa,
          alfa=210),
        S(cuerpo, "#ffffff", alfa=55, cue=cue, capa=capa + 2),
        S(np.array([(x0 + 18, base - alto + 20), (x0 + 34, base - alto + 20), (x0 + 44, base - 30), (x0 + 30, base - 30)]),
          "#ffffff", alfa=120, cue=cue, capa=capa + 3),
        L([np.vstack([cuerpo, cuerpo[:1]])], cue=cue, capa=capa + 3),
    ], y_liq


def cubo(cx, cy, l=110, color=HIELO, cue=None, capa=1, anim=None):
    caras = [
        np.array([(cx - l / 2, cy - l * 0.25), (cx, cy - l * 0.5), (cx + l / 2, cy - l * 0.25), (cx, cy)]),
        np.array([(cx - l / 2, cy - l * 0.25), (cx, cy), (cx, cy + l * 0.55), (cx - l / 2, cy + l * 0.3)]),
        np.array([(cx, cy), (cx + l / 2, cy - l * 0.25), (cx + l / 2, cy + l * 0.3), (cx, cy + l * 0.55)]),
    ]
    return [
        S(caras[0], luz(color, 0.4), cue=cue, capa=capa, anim=anim, alfa=235),
        S(caras[1], color, cue=cue, capa=capa, anim=anim, alfa=235),
        S(caras[2], luz(color, -0.2), cue=cue, capa=capa, anim=anim, alfa=235),
        L([np.vstack([c, c[:1]]) for c in caras], cue=cue, capa=capa + 1, anim=anim),
    ]


def molecula(cx, cy, s=1.0, ang=0, cue=None, capa=5):
    a = math.radians(ang)
    els = []
    for d in (-52, 52):
        b = a + math.radians(d)
        els += esfera(cx + 34 * s * math.sin(b), cy + 34 * s * math.cos(b), 13 * s, "#f8f9fa", cue=cue, capa=capa,
                      borde=False)
    els += esfera(cx, cy, 22 * s, ROJO, cue=cue, capa=capa + 1, borde=False)
    return els


def escenas():
    v1, y1 = vaso(540, 1350, "#90e0ef", 0.65, alto=520, ancho=360, cue="agua")
    e1 = Escena(
        "Casi todo en la naturaleza pesa más al congelarse. El agua, no. Y gracias a eso hay vida en los lagos.",
        v1 + cubo(480, y1 - 10, 130, cue="agua", capa=1) + cubo(610, y1 + 5, 100, cue="agua", capa=1) + [
            T("el hielo flota", (540, 560), tam=100, color=AZUL, cue="congelarse"),
            T("¡y eso salva vidas!", (540, 1480), tam=88, color=VERDE, cue="vida"),
        ],
    )

    va, ya = vaso(300, 1300, "#ffe066", 0.7, cue="cera")
    vb, yb = vaso(780, 1300, "#90e0ef", 0.7, cue="hielo")
    e2 = Escena(
        "Si echas un trozo de cera sólida en cera derretida, se hunde. Pero el hielo, en el agua, flota.",
        va + vb + cubo(300, 1220, 90, color="#f4a261", cue="hunde", capa=1) + cubo(780, yb - 5, 100, cue="flota", capa=1)
        + [
            T("cera", (300, 760), tam=80, color="#e09f3e", cue="cera"),
            T("se hunde", (300, 1400), tam=70, color=ROJO, cue="hunde"),
            T("hielo", (780, 760), tam=80, color=AZUL, cue="hielo"),
            T("flota", (780, 1400), tam=70, color=VERDE, cue="flota"),
        ],
    )

    desorden = []
    rng = np.random.default_rng(2)
    for k in range(10):
        desorden += molecula(rng.uniform(140, 440), rng.uniform(820, 1260), 0.9, rng.uniform(0, 360), cue="moléculas")
    red = []
    lineas = []
    centros = []
    for hx, hy in [(760, 960), (760 + 130 * 1.5, 960 + 130 * math.sqrt(3) / 2)]:
        vert = [(hx + 130 * math.cos(math.radians(60 * k)), hy + 130 * math.sin(math.radians(60 * k))) for k in range(6)]
        for k in range(6):
            lineas.append(np.array([vert[k], vert[(k + 1) % 6]]))
            if all(math.dist(vert[k], c) > 5 for c in centros):
                centros.append(vert[k])
    red.append(E(lineas, color="#90e0ef", ancho=5, cue="hexágonos", capa=4))
    for (x, y) in centros:
        red += molecula(x, y, 0.9, 0, cue="ordenan")
    e3 = Escena(
        "Al congelarse, las moléculas de agua se ordenan en una red de hexágonos, con huecos entre ellas.",
        desorden + red + [
            T("líquida", (290, 1380), tam=72, color=AZUL, cue="moléculas"),
            T("hielo", (800, 1380), tam=72, color="#0096c7", cue="ordenan"),
            T("¡con huecos!", (540, 560), tam=100, color="#0096c7", cue="huecos"),
        ],
    )

    botella = rect(410, 720, 260, 640, r=90)[0]
    grieta = np.array([(500, 900), (540, 960), (510, 1020), (560, 1090), (530, 1160)])
    e4 = Escena(
        "Esos huecos hacen que el hielo ocupe un nueve por ciento más. Por eso una botella llena de agua puede reventar "
        "en el congelador.",
        [
            S(botella + np.array([14, 22]), "#000000", alfa=40, blur=16, capa=-1, cue="botella"),
            S(botella, ("lineal", (410, 0), (670, 0), ["#e0fbfc", HIELO, "#90e0ef"]), cue="botella", capa=1, alfa=230),
            S(rect(480, 650, 120, 80, r=14)[0], "#0077b6", cue="botella", capa=2),
            L([botella], cue="botella", capa=3),
            E([grieta], color="#023e8a", ancho=7, cue="reventar", capa=4),
            E(flecha((680, 1000), (800, 1000), cabeza=28) + flecha((400, 1000), (280, 1000), cabeza=28), color=ROJO,
              ancho=10, cue="ocupe", capa=5),
            T("+9%", (540, 560), tam=170, color=ROJO, cue="nueve"),
            T("¡crac!", (840, 860), tam=100, color="#023e8a", cue="reventar"),
        ],
    )

    iceberg_arriba = np.array([(420, 1000), (480, 880), (540, 830), (610, 900), (660, 1000)])
    iceberg_abajo = curva([(420, 1000), (330, 1150), (360, 1380), (540, 1500), (720, 1380), (760, 1150), (660, 1000)])[0]
    e5 = Escena(
        "Y como el hielo pesa menos que el agua, flota. Un iceberg esconde bajo el mar cerca del noventa por ciento "
        "de su tamaño.",
        [
            S(np.vstack([iceberg_arriba, iceberg_abajo[::-1]]), ("lineal", (0, 830), (0, 1500),
                                                                 ["#ffffff", HIELO, "#48cae4"]), cue="iceberg", capa=1),
            L([iceberg_arriba, iceberg_abajo], cue="iceberg", capa=2),
            S(rect(0, 1000, 1080, 700)[0], ("lineal", (0, 1000), (0, 1700), ["#48cae4", "#023e8a"]), cue="flota",
              capa=10, alfa=150),
            E([np.c_[np.linspace(0, 1080, 100), 1000 + 6 * np.sin(np.linspace(0, 16, 100))]], color="#ffffff",
              ancho=5, cue="flota", capa=11, temb=0),
            T("10%", (840, 900), tam=95, color="#495057", cue="iceberg"),
            T("90%", (840, 1300), tam=130, color="#ffffff", cue="noventa"),
        ],
    )

    peces = []
    for x, y, d in [(330, 1300, 1), (700, 1400, -1), (560, 1220, 1)]:
        cuerpo = ell(x, y, 60, 28)
        cola = np.array([(x - d * 55, y), (x - d * 95, y - 30), (x - d * 95, y + 30)])
        peces += [S([cuerpo, cola], ("lineal", (x - 60, 0), (x + 60, 0), ["#ffb703", "#fb8500"]), cue="peces", capa=3),
                  L([cuerpo], cue="peces", capa=4)]
    e6 = Escena(
        "Gracias a eso, los lagos se congelan de arriba abajo. El hielo hace de tapa, y debajo el agua sigue líquida, a "
        "unos cuatro grados. Y los peces sobreviven al invierno.",
        [
            S(rect(0, 980, 1080, 700)[0], ("lineal", (0, 980), (0, 1680), ["#48cae4", "#023e8a"]), cue="lagos", capa=1),
            S(rect(0, 930, 1080, 90)[0], ("lineal", (0, 930), (0, 1020), ["#ffffff", HIELO]), cue="tapa", capa=2),
            L([np.array([(0, 1020), (1080, 1020)])], cue="tapa", capa=2),
            T("hielo", (900, 975), tam=60, color="#0096c7", cue="tapa"),
            T("4 °C", (540, 1560), tam=100, color="#ffffff", cue="cuatro"),
            *peces,
            T("¡los peces sobreviven!", (540, 560), tam=82, color=VERDE, cue="sobreviven"),
        ],
    )

    e7 = pregunta("¿Te ha explotado alguna vez una botella en el congelador? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
