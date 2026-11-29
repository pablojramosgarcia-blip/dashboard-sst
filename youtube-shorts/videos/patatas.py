"""Las patatas fritas de bolsa: la leyenda del cocinero enfadado."""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cta, ell, metadatos, pregunta, vapor)

REALISTA = True
SLUG = "030-patatas-fritas"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Las patatas fritas nacieron de un cocinero ENFADADO 🥔😠",
    "Cuenta la leyenda que en 1853 un cliente devolvió sus patatas por gruesas y el cocinero las cortó finísimas para "
    "fastidiarle… y le encantaron. Además: por qué crujen y por qué la bolsa lleva nitrógeno. 🥔\n\n"
    "¿Cuál es tu sabor favorito? Te leo 👇",
    ["patatas fritas", "comida", "historia", "inventos por accidente", "curiosidades"],
    "Las patatas fritas nacieron de un cocinero ENFADADO 🥔😠 👇",
)
PATATA, DORADA = "#e9c46a", "#f4a261"


def chip(cx, cy, r=70, rot=0, cue=None, capa=0, anim=None, color=DORADA):
    forma = ell(cx, cy, r, r * 0.62, rot=rot)
    return [
        S(forma, ("radial", (cx - r * 0.3, cy - r * 0.2), r * 1.3, ["#ffe8a3", color, luz(color, -0.3)]), cue=cue,
          capa=capa, anim=anim),
        S(ell(cx + r * 0.2, cy + r * 0.1, r * 0.18, r * 0.1, rot=rot), luz(color, -0.25), alfa=150, cue=cue, capa=capa,
          anim=anim),
        L([forma], cue=cue, capa=capa + 1, anim=anim),
    ]


def plato(cx, cy, cue=None, capa=0):
    return [sombra(cx + 10, cy + 70, 330, 40, cue=cue)] + disco(cx, cy, 320, 110, 22, "#f8f9fa", cue=cue, capa=capa) + [
        S(ell(cx, cy + 4, 230, 78), ("radial", (cx - 60, cy - 20), 250, ["#ffffff", "#dee2e6"]), cue=cue, capa=capa + 1)]


def cara_enfadada(cx, cy, r=110, cue=None, capa=10):
    from videos.comun import PIEL
    return esfera(cx, cy, r, "#ff8fa3", cue=cue, capa=capa) + [
        L([np.array([(cx - r * 0.6, cy - r * 0.45), (cx - r * 0.15, cy - r * 0.25)]),
           np.array([(cx + r * 0.6, cy - r * 0.45), (cx + r * 0.15, cy - r * 0.25)])]
          + arco(cx, cy + r * 0.55, r * 0.35, 200, 340), cue=cue, capa=capa + 2, ancho=8),
        *esfera(cx - r * 0.35, cy - r * 0.05, r * 0.09, "#212529", cue=cue, capa=capa + 1, borde=False),
        *esfera(cx + r * 0.35, cy - r * 0.05, r * 0.09, "#212529", cue=cue, capa=capa + 1, borde=False),
    ]


def escenas():
    montón = []
    for k, (x, y, r, rot) in enumerate([(430, 1060, 80, -20), (600, 1040, 90, 25), (520, 980, 85, 5), (680, 1100, 70, -35),
                                        (380, 1120, 70, 40)]):
        montón += chip(x, y, r, rot, cue="patatas", capa=k * 2 + 3)
    e1 = Escena(
        "Las patatas fritas de bolsa nacieron, según la leyenda, de un cocinero muy enfadado.",
        plato(540, 1150, cue="patatas") + montón + cara_enfadada(840, 680, 90, cue="enfadado") + [
            T("¡un cocinero enfadado!", (540, 1500), tam=85, color=ROJO, cue="enfadado"),
        ],
    )

    gruesas = []
    for k in range(7):
        x = 360 + k * 55
        gruesas.append(rect(x, 960 + (k % 2) * 30, 46, 180, r=10)[0])
    e2 = Escena(
        "Cuenta la historia que en mil ochocientos cincuenta y tres, en Estados Unidos, un cliente devolvió sus patatas "
        "porque estaban demasiado gruesas.",
        plato(540, 1150, cue="cliente") + [
            S(gruesas, ("lineal", (360, 0), (760, 0), ["#ffe8a3", PATATA]), cue="patatas", capa=5),
            L(gruesas, cue="patatas", capa=6),
            T("1853", (540, 520), tam=150, color=ROJO, cue="cincuenta"),
            T("«¡demasiado gruesas!»", (540, 1480), tam=82, color="#495057", cue="gruesas"),
        ],
    )

    patata = ell(380, 1040, 200, 130, rot=-10)
    laminas = []
    for k in range(5):
        laminas += chip(700 + k * 40, 900 + k * 70, 75, 15, cue="finísimas", capa=k * 2 + 6)
    cuchillo = np.array([(560, 760), (840, 760), (840, 800), (560, 830)])
    e3 = Escena(
        "El cocinero, George Crum, harto, las cortó finísimas, las frió hasta dejarlas crujientes, y les echó mucha sal. "
        "Para fastidiarle.",
        [
            S(patata, ("radial", (330, 990), 240, ["#f1d5a5", "#c9a227", "#8a6d1d"]), cue="cocinero", capa=1),
            L([patata], cue="cocinero", capa=2),
            S(cuchillo, ("lineal", (0, 760), (0, 830), ["#f8f9fa", "#868e96"]), cue="cortó", capa=4),
            S(rect(840, 755, 150, 50, r=14)[0], "#3d2b1f", cue="cortó", capa=4),
            *laminas,
            T("George Crum", (540, 520), tam=95, cue="George"),
            T("¡finísimas!", (540, 1480), tam=110, color="#e09f3e", cue="finísimas"),
        ],
    )

    recetario = rect(600, 820, 300, 380, r=12)[0]
    e4 = Escena(
        "Pero al cliente le encantaron. Aunque los historiadores creen que es una leyenda: ya había recetas de patatas "
        "fritas en láminas años antes.",
        plato(320, 1200, cue="encantaron") + chip(320, 1170, 90, 10, cue="encantaron", capa=4) + [
            check(320, 940, tam=1.2, cue="encantaron"),
            S(recetario + np.array([12, 20]), "#000000", alfa=40, blur=14, capa=-1, cue="recetas"),
            S(recetario, ("lineal", (600, 0), (900, 0), ["#9c6644", "#7f5539"]), cue="recetas", capa=1),
            L([recetario], cue="recetas", capa=2),
            T("recetas", (750, 990), tam=56, color="#ffffff", cue="recetas"),
            T("antiguas", (750, 1050), tam=56, color="#ffffff", cue="recetas"),
            T("¿leyenda?", (540, 560), tam=120, color=AZUL, cue="leyenda"),
        ],
    )

    e5 = Escena(
        "¿Y por qué crujen? Al freírlas, el agua de la patata se evapora, y queda una lámina fina y seca de almidón.",
        chip(540, 1080, 230, 0, cue="crujen", capa=2) + vapor(540, 900, n=5, sep=70, alto=260, cue="evapora", capa=5) + [
            T("¡crunch!", (540, 520), tam=130, color="#e09f3e", cue="crujen"),
            T("el agua se evapora", (540, 1420), tam=82, color=AZUL, cue="agua"),
            T("almidón seco y fino", (540, 1520), tam=72, color="#495057", cue="almidón"),
        ],
    )

    bolsa = curva([(330, 760), (360, 700), (540, 680), (720, 700), (750, 760), (780, 1100), (750, 1420), (540, 1440),
                   (330, 1420), (300, 1100), (330, 760)])[0]
    moleculas = []
    for (x, y) in [(440, 900), (620, 960), (500, 1120), (660, 1240), (420, 1280)]:
        moleculas += esfera(x - 18, y, 22, "#4ea8de", cue="nitrógeno", capa=5, borde=False)
        moleculas += esfera(x + 18, y, 22, "#4ea8de", cue="nitrógeno", capa=5, borde=False)
    e6 = Escena(
        "Y otra curiosidad: la bolsa no está llena de aire, sino de nitrógeno. Así las patatas no se ponen rancias, y "
        "no se rompen.",
        [
            S(bolsa + np.array([14, 24]), "#000000", alfa=40, blur=18, capa=-1, cue="bolsa"),
            S(bolsa, ("lineal", (300, 0), (780, 0), ["#ffd166", "#f77f00", "#c75000"]), cue="bolsa", capa=1),
            S(ell(460, 900, 40, 160, rot=10), "#ffffff", alfa=80, cue="bolsa", capa=2),
            L([bolsa], cue="bolsa", capa=3),
            *moleculas,
            T("N2", (880, 900), tam=110, color=AZUL, cue="nitrógeno", fuente="Nunito-ExtraBold.ttf"),
            T("nitrógeno", (880, 1020), tam=60, color=AZUL, cue="nitrógeno"),
            T("¡no se ponen rancias!", (540, 1560), tam=78, color=VERDE, cue="rancias"),
        ],
    )

    e7 = pregunta("¿Cuál es tu sabor de patatas fritas favorito? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
