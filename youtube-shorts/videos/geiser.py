"""¿Por qué el refresco de cola explota con caramelos de menta?"""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, persona, pregunta)

REALISTA = True
SLUG = "027-geiser-cola"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué el refresco EXPLOTA con caramelos de menta? 🥤💥",
    "No es una reacción química: el refresco tiene muchísimo gas disuelto y la superficie del caramelo está llena de "
    "agujeritos donde nacen millones de burbujas a la vez. Y no, no te explota el estómago: es un mito. 💥\n\n"
    "¿Lo has probado? Te leo 👇",
    ["experimento", "refresco", "ciencia en casa", "física", "curiosidades"],
    "¿Por qué el refresco EXPLOTA con caramelos de menta? 🥤💥 No es química 👇",
)
COLA = "#5e2a0c"


def botella(cx, base, s=1.0, cue=None, capa=0, nivel=0.85):
    k = s
    contorno = curva([(cx - 90 * k, base), (cx - 100 * k, base - 120 * k), (cx - 95 * k, base - 420 * k),
                      (cx - 70 * k, base - 520 * k), (cx - 32 * k, base - 600 * k), (cx - 30 * k, base - 650 * k)])[0]
    der = contorno * np.array([-1, 1]) + np.array([2 * cx, 0])
    forma = np.vstack([contorno, der[::-1]])
    y_liq = base - 600 * k * nivel
    liq = np.array([p for p in forma if p[1] >= y_liq])
    return [
        S(ell(cx + 10, base + 6, 110 * k, 18 * k), "#000000", alfa=45, blur=12, cue=cue, capa=capa - 1),
        S(liq, ("lineal", (cx - 100 * k, 0), (cx + 100 * k, 0), ["#8b4513", COLA, "#2b1105"]), cue=cue, capa=capa,
          alfa=235),
        S(rect(cx - 98 * k, base - 330 * k, 196 * k, 120 * k, r=6)[0], ("lineal", (0, base - 330 * k), (0, base - 210 * k),
                                                                        ["#2a9d8f", "#1d6f66"]), cue=cue, capa=capa + 1),
        S(rect(cx - 30 * k, base - 680 * k, 60 * k, 40 * k, r=8)[0], "#e63946", cue=cue, capa=capa + 1),
        S(forma, "#ffffff", alfa=45, cue=cue, capa=capa + 2),
        L([np.vstack([forma, forma[:1]])], cue=cue, capa=capa + 3),
    ]


def caramelo(cx, cy, r=60, cue=None, capa=6, anim=None):
    return [
        S(ell(cx, cy, r, r * 0.55), ("radial", (cx - r * 0.3, cy - r * 0.2), r * 1.2, ["#ffffff", "#e9ecef", "#adb5bd"]),
          cue=cue, capa=capa, anim=anim),
        L([ell(cx, cy, r, r * 0.55)], cue=cue, capa=capa + 1, anim=anim),
    ]


def burbujas(xs, ys, r=8, cue=None, capa=5, color="#ffffff", delay=0.0):
    return [L([ell(x, y, r, r) for x, y in zip(xs, ys)], cue=cue, capa=capa, color=color, delay=delay)]


def escenas():
    e1 = Escena(
        "¿Por qué un refresco de cola sale disparado si le echas caramelos de menta? Y no: no es una reacción química.",
        botella(540, 1500, 1.1) + caramelo(540, 760, 50, cue="caramelos") + [
            T("¿por qué explota?", (540, 520), tam=95, color=ROJO, cue="disparado"),
            cruz(860, 1100, tam=0.8, cue="química"),
            T("no es química", (820, 1250), tam=62, color=ROJO, cue="química"),
        ],
    )

    rng = np.random.default_rng(1)
    xs, ys = rng.uniform(470, 610, 30), rng.uniform(1000, 1480, 30)
    e2 = Escena(
        "El refresco tiene muchísimo gas disuelto, apretado a presión. Está deseando escapar, pero necesita un sitio "
        "donde formar burbujas.",
        botella(540, 1500, 1.1) + burbujas(xs, ys, r=6, cue="gas") + [
            T("gas apretado", (540, 560), tam=95, color=AZUL, cue="gas"),
            T("¿dónde hago burbujas?", (540, 680), tam=72, color="#495057", cue="burbujas"),
        ],
    )

    sup = [(140, 1050)]
    for x in range(160, 960, 40):
        sup += [(x, 1050 - rng.uniform(0, 30)), (x + 20, 1085 + rng.uniform(0, 30))]
    sup += [(940, 1050), (940, 1400), (140, 1400)]
    e3 = Escena(
        "La superficie del caramelo parece lisa. Pero al microscopio, está llena de agujeritos diminutos.",
        caramelo(250, 650, 90, cue="superficie") + [
            E(linea((330, 690), (540, 900)), color="#adb5bd", ancho=4, cue="microscopio", capa=3),
            S(np.array(sup), ("lineal", (0, 1000), (0, 1400), ["#f8f9fa", "#adb5bd"]), cue="microscopio", capa=2),
            L([np.array(sup)], cue="microscopio", capa=3),
            T("¡llena de agujeritos!", (540, 1520), tam=88, color=ROJO, cue="agujeritos"),
        ],
    )

    nacen = []
    for x in range(180, 940, 40):
        for j in range(3):
            nacen.append((x + 20 + rng.uniform(-8, 8), 1030 - j * 60 - rng.uniform(0, 30)))
    e4 = Escena(
        "Cada agujerito es un punto perfecto para que nazca una burbuja. Millones a la vez.",
        [
            S(np.array(sup), ("lineal", (0, 1000), (0, 1400), ["#f8f9fa", "#adb5bd"]), capa=2),
            L([np.array(sup)], capa=3),
            *burbujas([p[0] for p in nacen], [p[1] for p in nacen], r=14, cue="nazca", color="#0096c7"),
            T("¡millones a la vez!", (540, 560), tam=100, color="#0096c7", cue="Millones"),
        ],
    )

    chorro = curva([(500, 820), (470, 600), (430, 420), (540, 330), (650, 420), (610, 600), (580, 820)])[0]
    e5 = Escena(
        "Además, los caramelos pesan y se hunden. Así que hacen burbujas por toda la botella, y el gas empuja el líquido "
        "hacia arriba, de golpe.",
        botella(540, 1500, 1.1) + caramelo(540, 1430, 40, cue="hunden") + burbujas(xs, ys, r=10, cue="burbujas") + [
            S(chorro, ("lineal", (0, 330), (0, 820), ["#c08552", COLA]), cue="arriba", capa=8, alfa=230,
              aparicion="abajo_arriba"),
            *[x for (gx, gy, gr) in [(420, 380, 18), (680, 400, 15), (380, 520, 12), (700, 560, 14), (470, 300, 12),
                                       (620, 290, 16)] for x in esfera(gx, gy, gr, "#8b4513", cue="arriba", capa=9,
                                                                       borde=False)],
            T("¡de golpe!", (840, 640), tam=95, color=ROJO, cue="golpe"),
        ],
    )

    alto = curva([(480, 1150), (440, 800), (420, 500), (540, 380), (660, 500), (640, 800), (600, 1150)])[0]
    e6 = Escena(
        "El chorro puede subir varios metros. Y no: comerte las dos cosas a la vez no te hará explotar el estómago. "
        "Es un mito.",
        botella(540, 1500, 0.6) + persona(860, 1500, alto=520, camisa="#2a9d8f", cue="metros") + [
            S(alto, ("lineal", (0, 380), (0, 1150), ["#c08552", COLA]), cue="chorro", capa=8, alfa=230,
              aparicion="abajo_arriba"),
            T("¡varios metros!", (220, 600), tam=78, color=ROJO, cue="metros"),
            T("¡MITO!", (220, 1100), tam=120, color=ROJO, cue="mito"),
            cruz(220, 1260, tam=0.6, cue="mito"),
        ],
    )

    e7 = pregunta("¿Has hecho alguna vez este experimento? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
