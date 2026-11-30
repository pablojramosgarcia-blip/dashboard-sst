"""¿Por qué el cielo es azul y el atardecer naranja?"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, cta, ell, metadatos, persona, pregunta)

REALISTA = True
SLUG = "025-cielo-azul"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué el cielo es AZUL… y el atardecer NARANJA? 🌅",
    "La luz del Sol es una mezcla de colores y el aire desvía mucho más el azul que el rojo. Al atardecer la luz "
    "cruza tanto aire que el azul se pierde y solo llega el naranja. ¡Y en Marte pasa al revés! 🔴\n\n"
    "¿Cielo azul o atardecer? Te leo 👇",
    ["cielo azul", "atardecer", "luz", "física", "curiosidades"],
    "¿Por qué el cielo es AZUL… y el atardecer NARANJA? 🌅 Es la misma razón 👇",
)
ARCOIRIS = ["#e63946", "#f77f00", "#ffd60a", "#2a9d8f", "#3a86ff", "#4361ee", "#7209b7"]


def sol(cx, cy, r=90, cue=None, capa=5, color="#ffd60a"):
    return [S(ell(cx, cy, r * 2.2, r * 2.2), color, alfa=70, blur=r * 0.7, cue=cue, capa=capa - 1),
            *esfera(cx, cy, r, color, cue=cue, capa=capa, borde=False)]


def cielo(color_arriba, color_abajo, y0=300, y1=1300, cue=None, capa=-3):
    return S(rect(0, y0, 1080, y1 - y0)[0], ("lineal", (0, y0), (0, y1), [color_arriba, color_abajo]), cue=cue,
             capa=capa)


def escenas():
    e1 = Escena(
        "¿Por qué el cielo es azul, y al atardecer se vuelve naranja? Es exactamente la misma razón.",
        [
            S(rect(0, 380, 540, 1250)[0], ("lineal", (0, 380), (0, 1630), ["#48cae4", "#caf0f8"]), cue="azul", capa=-3),
            S(rect(540, 380, 540, 1250)[0], ("lineal", (0, 380), (0, 1630), ["#3d348b", "#f77f00", "#ffba08"]),
              cue="naranja", capa=-3),
            *sol(270, 700, 70, cue="azul"),
            *sol(810, 1420, 90, cue="naranja", color="#ff7b00"),
            T("¿azul?", (270, 1100), tam=110, color="#ffffff", cue="azul"),
            T("¿naranja?", (810, 900), tam=100, color="#ffffff", cue="naranja"),
        ],
    )

    prisma = np.array([(540, 820), (700, 1120), (380, 1120)])
    fan = [np.array([(620, 980), (980, 760 + k * 70)]) for k in range(7)]
    e2 = Escena(
        "La luz del Sol parece blanca, pero en realidad es una mezcla de todos los colores.",
        sol(160, 700, 80, cue="Sol") + [
            E([np.array([(220, 760), (470, 980)])], color="#ffffff", ancho=24, cue="blanca", capa=3),
            E([np.array([(220, 760), (470, 980)])], color="#ffd60a", ancho=8, cue="blanca", capa=4, alfa=150),
            S(prisma, ("lineal", (380, 0), (700, 0), ["#e0fbfc", "#90e0ef"]), cue="blanca", capa=5, alfa=200),
            L([np.vstack([prisma, prisma[:1]])], cue="blanca", capa=6),
            *[E([f], color=c, ancho=14, cue="colores", capa=4, delay=0.05 * i) for i, (f, c) in enumerate(zip(fan, ARCOIRIS))],
            T("¡todos los colores!", (540, 1400), tam=95, color="#7209b7", cue="colores"),
        ],
    )

    moleculas = []
    rng = np.random.default_rng(5)
    for k in range(9):
        x, y = rng.uniform(380, 760), rng.uniform(780, 1220)
        moleculas += esfera(x, y, 18, "#adb5bd", cue="moléculas", capa=4, borde=False)
    azules = []
    for a in range(0, 360, 40):
        azules += flecha((560, 1000), (560 + 230 * math.cos(math.radians(a)), 1000 + 230 * math.sin(math.radians(a))),
                         cabeza=20)
    e3 = Escena(
        "Al entrar en la atmósfera, la luz choca con las moléculas del aire. Y estas desvían mucho más la luz azul que "
        "la roja.",
        moleculas + [
            E([np.array([(80, 1000), (1000, 1000)])], color=ROJO, ancho=10, cue="roja", capa=3),
            E(azules, color=AZUL, ancho=7, cue="desvían", capa=5),
            T("azul: rebota", (540, 560), tam=95, color=AZUL, cue="azul"),
            T("roja: sigue recta", (540, 1440), tam=88, color=ROJO, cue="roja"),
        ],
    )

    rebotes = []
    for (x0, y0, x1, y1) in [(200, 500, 400, 900), (800, 520, 600, 920), (500, 480, 520, 900), (950, 800, 640, 1050),
                             (120, 820, 420, 1060)]:
        rebotes += flecha((x0, y0), (x1, y1), cabeza=20)
    e4 = Escena(
        "Esa luz azul rebota por todo el cielo, y nos llega desde todas partes. Por eso lo vemos azul.",
        [
            cielo("#0096c7", "#caf0f8", cue="azul"),
            S(rect(0, 1300, 1080, 400)[0], ("lineal", (0, 1300), (0, 1700), ["#95d5b2", "#2d6a4f"]), cue="azul", capa=-2),
            E(rebotes, color="#ffffff", ancho=7, cue="rebota", capa=3),
            *persona(540, 1420, alto=380, camisa="#e76f51", pantalon="#264653", cue="llega", capa=4),
            T("¡azul!", (540, 600), tam=140, color="#ffffff", cue="vemos"),
        ],
    )

    e5 = Escena(
        "Al atardecer, el Sol está bajo, y su luz atraviesa mucho más aire. El azul se pierde por el camino, y solo nos "
        "llegan el naranja y el rojo.",
        [
            cielo("#3d348b", "#ff9e00", y1=1350, cue="atardecer"),
            S(ell(540, 2300, 1100, 1000), ("radial", (540, 1500), 1200, ["#2d6a4f", "#1b4332"]), cue="atardecer",
              capa=-2),
            *sol(130, 1260, 80, cue="Sol", color="#ff7b00"),
            E([np.array([(200, 1250), (520, 1330)])], color="#ff7b00", ancho=14, cue="atraviesa", capa=3),
            E([np.array([(200, 1250), (330, 1220)]), np.array([(260, 1265), (360, 1180)])], color=AZUL, ancho=6,
              cue="pierde", capa=3),
            E(flecha((560, 760), (560, 1100), cabeza=26), color="#ffffff", ancho=8, cue="aire", capa=3, alfa=120),
            T("mucho más aire", (720, 700), tam=78, color="#ffffff", cue="aire"),
            T("solo llega el naranja", (540, 1540), tam=78, color="#ffd60a", cue="naranja"),
        ],
    )

    e6 = Escena(
        "Lo explicó Lord Rayleigh en mil ochocientos setenta y uno. Y en Marte pasa al revés: el cielo de día es rojizo, "
        "y los atardeceres, azulados.",
        [
            T("Lord Rayleigh · 1871", (540, 520), tam=82, cue="Rayleigh"),
            *esfera(540, 1000, 240, "#c1440e", cue="Marte", capa=1),
            S(ell(470, 920, 70, 40), "#8d2b0b", alfa=150, cue="Marte", capa=2),
            S(ell(620, 1090, 90, 50), "#8d2b0b", alfa=150, cue="Marte", capa=2),
            T("Marte", (540, 1330), tam=100, color="#c1440e", cue="Marte"),
            S(ell(880, 650, 100, 100), ("radial", (880, 650), 110, ["#bde0fe", "#3a86ff"]), cue="azulados", capa=3),
            T("atardecer azul", (870, 800), tam=56, color=AZUL, cue="azulados"),
        ],
    )

    e7 = pregunta("¿Qué te gusta más: el cielo azul, o un buen atardecer? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
