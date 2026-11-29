"""Auriculares con cancelación de ruido: quitan el ruido con más ruido."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "016-cancelacion-ruido"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Estos auriculares quitan el ruido… con MÁS ruido 🎧🤯",
    "Unos micrófonos escuchan el ruido de fuera y un chip crea la onda contraria: al juntarse, se anulan. "
    "Funciona genial con el motor de un avión y peor con las voces. La idea se patentó en 1934. 🎧\n\n"
    "¿Dónde usas tú los auriculares? Te leo 👇",
    ["cancelación de ruido", "auriculares", "sonido", "física", "cómo funciona"],
    "Estos auriculares quitan el ruido… con MÁS ruido 🎧🤯 👇",
)
GRIS = "#343a40"


def cascos(cx, cy, s=1.0, cue=None, mics=False):
    k = s
    els = [sombra(cx, cy + 300 * k, 260 * k, 34 * k, cue=cue)]
    els.append(E(arco(cx, cy, 250 * k, 190, 350), color=luz(GRIS, -0.3), ancho=46 * k, cue=cue, capa=0, temb=0))
    els.append(E(arco(cx, cy, 250 * k, 195, 345), color="#6c757d", ancho=18 * k, cue=cue, capa=1, temb=0,
                 sonido=False))
    for lado in (-1, 1):
        x = cx + lado * 245 * k
        copa = ell(x, cy + 140 * k, 95 * k, 140 * k)
        cojin = ell(x - lado * 30 * k, cy + 140 * k, 60 * k, 115 * k)
        els += [
            S(copa, ("radial", (x - 30 * k, cy + 90 * k), 170 * k, ["#6c757d", GRIS, "#111111"]), cue=cue, capa=2),
            S(cojin, ("lineal", (x - 60 * k, 0), (x + 60 * k, 0), ["#495057", "#212529"]), cue=cue, capa=3),
            L([copa], cue=cue, capa=4),
            S(ell(x + lado * 20 * k, cy + 60 * k, 20 * k, 34 * k, rot=lado * 20), "#ffffff", alfa=70, cue=cue,
              capa=4),
        ]
        if mics:
            for dy in (-60, 40):
                els += esfera(x + lado * 70 * k, cy + (140 + dy) * k, 13 * k, "#ffd60a", cue=mics, capa=5,
                              borde=False)
    return els


def onda(x0, x1, y, amp, lo, fase=0.0, color=ROJO, cue=None, ancho=8, capa=5, delay=0.0):
    x = np.linspace(x0, x1, 240)
    pts = np.c_[x, y + amp * np.sin(2 * math.pi * (x - x0) / lo + fase)]
    return E([pts], color=color, ancho=ancho, cue=cue, capa=capa, temb=0, delay=delay)


def ruido(x, y, cue=None, capa=6):
    return E(arco(x, y, 50, -40, 40) + arco(x, y, 90, -40, 40) + arco(x, y, 130, -40, 40), color=ROJO, ancho=7,
             cue=cue, capa=capa)


def escenas():
    e1 = Escena(
        "Estos auriculares eliminan el ruido de tu alrededor… añadiendo todavía más ruido.",
        cascos(540, 860) + [
            T("¿con MÁS ruido?", (540, 1450), tam=110, color=ROJO, cue="añadiendo"),
        ],
    )

    particulas = []
    x = 140.0
    for k in range(48):
        dens = 0.5 + 0.5 * math.cos(2 * math.pi * (x - 140) / 260)
        x += 8 + 26 * (1 - dens)
        if x > 940:
            break
        particulas += esfera(x, 1280 + (k % 3) * 30 - 30, 7 + 4 * dens, "#4ea8de", cue="aprieta", capa=3,
                             borde=False, brillo=False)
    e2 = Escena(
        "El sonido es una onda: el aire se aprieta y se estira muy, muy rápido.",
        [
            onda(140, 940, 900, 140, 260, cue="onda", ancho=10),
            T("onda de sonido", (540, 560), tam=95, color=ROJO, cue="onda"),
            *particulas,
            T("se aprieta · se estira", (540, 1450), tam=78, color="#495057", cue="estira"),
        ],
    )

    e3 = Escena(
        "Cada auricular lleva pequeños micrófonos por fuera, que escuchan el ruido que te rodea.",
        cascos(540, 860, mics="micrófonos") + [
            ruido(900, 1000, cue="ruido"),
            E([np.array([(130, 1000), (90, 1000)])], color=ROJO, ancho=1, cue="ruido", alfa=0),
            T("micrófonos", (540, 560), tam=95, color="#e09f3e", cue="micrófonos"),
            T("escuchan el ruido", (540, 1450), tam=82, color=ROJO, cue="escuchan"),
        ],
    )

    e4 = Escena(
        "Un chip calcula, al instante, la onda contraria: donde el ruido sube, la nueva onda baja.",
        [
            onda(140, 940, 820, 110, 220, color=ROJO, cue="chip"),
            T("ruido", (540, 640), tam=78, color=ROJO, cue="chip"),
            onda(140, 940, 1200, 110, 220, fase=math.pi, color=AZUL, cue="contraria"),
            T("onda contraria", (540, 1390), tam=78, color=AZUL, cue="contraria"),
            E(flecha((250, 760), (250, 700), cabeza=22) + flecha((250, 1140), (250, 1260), cabeza=22), color="#212529",
              ancho=6, cue="sube", capa=8),
        ],
    )

    e5 = Escena(
        "Al juntarlas, se anulan. Y lo que llega a tu oído es casi silencio.",
        [
            onda(140, 940, 760, 90, 220, color=ROJO, cue="juntarlas", ancho=6),
            onda(140, 940, 760, 90, 220, fase=math.pi, color=AZUL, cue="juntarlas", ancho=6),
            T("+", (540, 900), tam=110, color="#495057", cue="juntarlas"),
            E([np.array([(140, 1100), (940, 1100)])], color=VERDE, ancho=12, cue="anulan", capa=8),
            T("=", (540, 1000), tam=110, color="#495057", cue="anulan"),
            T("¡silencio!", (540, 1300), tam=130, color=VERDE, cue="silencio"),
        ],
    )

    fus = rect(160, 640, 520, 100, r=50)[0]
    ala = np.array([(340, 700), (500, 700), (420, 830), (300, 830)])
    bocadillo = ell(760, 1220, 180, 100)
    e6 = Escena(
        "Funciona mejor con ruidos constantes y graves, como el motor de un avión. Con las voces, le cuesta más.",
        [
            S(ala, ("lineal", (300, 700), (500, 830), ["#adb5bd", "#6c757d"]), cue="avión", capa=1),
            S(fus, ("lineal", (0, 640), (0, 740), ["#ffffff", "#dee2e6", "#adb5bd"]), cue="avión", capa=2),
            S(np.array([(170, 670), (215, 670), (180, 560), (140, 560)]), ROJO, cue="avión", capa=1),
            L([fus, ala], cue="avión", capa=3),
            check(820, 690, tam=1.2, cue="avión", delay=0.4),
            T("motor: genial", (420, 940), tam=78, color=VERDE, cue="motor"),
            S(bocadillo, "#ffffff", cue="voces", capa=1),
            L([bocadillo, np.array([(650, 1290), (600, 1370), (700, 1310)])], cue="voces", capa=2),
            T("bla bla", (760, 1235), tam=78, color="#495057", cue="voces"),
            T("voces: regular", (420, 1450), tam=78, color="#e09f3e", cue="cuesta"),
        ],
    )

    e7 = Escena(
        "La idea la patentó el físico Paul Lueg en mil novecientos treinta y cuatro, mucho antes de que existieran "
        "estos auriculares.",
        cascos(540, 1020, s=0.75, cue="auriculares") + [
            T("1934", (540, 560), tam=150, color=ROJO, cue="treinta"),
            T("Paul Lueg", (540, 700), tam=88, cue="Paul"),
        ],
    )

    e8 = pregunta("¿Usas auriculares con cancelación de ruido? ¿Dónde? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
