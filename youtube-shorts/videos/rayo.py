"""¿Cómo se forma un rayo? (y el truco para saber a qué distancia está)"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, cta, ell, metadatos, pregunta, reloj, termometro)
from videos.gps import tierra

REALISTA = True
SLUG = "026-rayo"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Un RAYO está 5 veces más caliente que el Sol ⚡🌩️",
    "Los trocitos de hielo de la nube chocan y se cargan de electricidad. Cuando la diferencia es enorme, salta el "
    "rayo, calienta el aire a unos 30.000 °C y el aire explota: el trueno. Truco: segundos ÷ 3 = kilómetros. ⚡\n\n"
    "¿Te dan miedo las tormentas? Te leo 👇",
    ["rayos", "tormentas", "trueno", "Catatumbo", "ciencia", "curiosidades"],
    "Un RAYO está 5 veces más caliente que el Sol ⚡🌩️ 👇",
)
NUBE = "#495057"


def nube(cx, cy, s=1.0, cue=None, capa=2, oscura=True):
    k = s
    bolas = [(-220, 30, 120), (-90, -40, 150), (70, -60, 160), (220, 10, 130), (0, 50, 150)]
    cols = ["#adb5bd", "#495057", "#212529"] if oscura else ["#ffffff", "#e9ecef", "#ced4da"]
    return [S([ell(cx + dx * k, cy + dy * k, r * k, r * k * 0.85) for dx, dy, r in bolas],
              ("lineal", (0, cy - 220 * k), (0, cy + 180 * k), cols), cue=cue, capa=capa)]


def rayo(x0, y0, x1, y1, cue=None, capa=8, delay=0.0, seed=1):
    rng = np.random.default_rng(seed)
    pts = [(x0, y0)]
    n = 9
    for i in range(1, n):
        t = i / n
        pts.append((x0 + (x1 - x0) * t + rng.uniform(-70, 70), y0 + (y1 - y0) * t))
    pts.append((x1, y1))
    pts = np.array(pts)
    return [
        S(ell((x0 + x1) / 2, (y0 + y1) / 2, 160, abs(y1 - y0) / 2 + 60), "#caf0f8", alfa=110, blur=60, cue=cue,
          capa=capa - 1, delay=delay),
        E([pts], color="#90e0ef", ancho=26, cue=cue, capa=capa, delay=delay, temb=0, alfa=180),
        E([pts], color="#ffffff", ancho=10, cue=cue, capa=capa + 1, delay=delay, temb=0),
    ]


def signos(lista, signo, color, cue, tam=120):
    return [T(signo, p, tam=tam, color=color, cue=cue, fuente="Nunito-ExtraBold.ttf", capa=40) for p in lista]


def escenas():
    e1 = Escena(
        "Un rayo puede calentar el aire a unos treinta mil grados. Cinco veces más que la superficie del Sol.",
        [S(rect(0, 300, 1080, 1400)[0], ("lineal", (0, 300), (0, 1700), ["#14213d", "#3a506b"]), capa=-3)]
        + nube(540, 640, 1.1, cue="rayo") + rayo(760, 760, 860, 1550, cue="rayo") + [
            T("30.000 °C", (440, 1150), tam=140, color="#ffd60a", cue="treinta"),
            T("5 × el Sol", (440, 1300), tam=95, color="#ffffff", cue="Cinco"),
        ],
    )

    hielos = []
    rng = np.random.default_rng(4)
    for k in range(16):
        x, y = rng.uniform(260, 820), rng.uniform(880, 1180)
        a = {"tipo": "vibrar", "cue": "chocan", "amp": 10, "freq": 3 + rng.uniform(0, 2), "fase": rng.uniform(0, 6)}
        hielos += esfera(x, y, 14, "#e0fbfc", cue="hielo", capa=4, borde=False, anim=a)
    e2 = Escena(
        "Dentro de una nube de tormenta, millones de trocitos de hielo chocan entre sí, y se cargan de electricidad.",
        nube(540, 1020, 1.5, cue="nube") + hielos + [
            T("trocitos de hielo", (540, 560), tam=90, color="#0096c7", cue="hielo"),
            T("¡se cargan!", (540, 1460), tam=110, color="#ffd60a", cue="electricidad"),
        ],
    )

    e3 = Escena(
        "Arriba se acumulan las cargas positivas, y abajo, las negativas. Y el suelo, debajo, se carga al revés.",
        nube(540, 820, 1.5, cue="Arriba") + [
            *signos([(380, 700), (540, 680), (700, 700)], "+", ROJO, "positivas"),
            *signos([(380, 960), (540, 990), (700, 960)], "–", AZUL, "negativas", tam=150),
            S(rect(0, 1380, 1080, 320)[0], ("lineal", (0, 1380), (0, 1700), ["#95d5b2", "#2d6a4f"]), cue="suelo",
              capa=1),
            *signos([(300, 1450), (540, 1460), (780, 1450)], "+", ROJO, "revés"),
        ],
    )

    e4 = Escena(
        "Cuando la diferencia es enorme, salta la chispa: el rayo, con cientos de millones de voltios.",
        [S(rect(0, 300, 1080, 1400)[0], ("lineal", (0, 300), (0, 1700), ["#14213d", "#3a506b"]), capa=-3)]
        + nube(540, 700, 1.3) + rayo(540, 840, 470, 1450, cue="chispa", seed=3) + [
            S(rect(0, 1440, 1080, 260)[0], "#1b4332", capa=1),
            T("¡cientos de millones de voltios!", (540, 1560), tam=70, color="#ffd60a", cue="millones"),
        ],
    )

    ondas = []
    for r in (120, 220, 320, 420):
        ondas += circulo(540, 1050, r)
    e5 = Escena(
        "El aire se calienta tan de golpe, que explota hacia fuera. Y eso es el trueno.",
        [
            E(ondas, color="#adb5bd", ancho=7, cue="explota", capa=2),
            *rayo(540, 600, 540, 1500, cue="aire", seed=7),
            T("¡BUM!", (540, 1050), tam=180, color=ROJO, cue="trueno"),
        ],
    )

    e6 = Escena(
        "Un truco: cuenta los segundos entre el rayo y el trueno, y divide entre tres. Esos son los kilómetros a los que "
        "está la tormenta.",
        reloj(300, 1000, 150, h=12, m=0, cue="segundos",
              anim_agujas={"tipo": "girar", "cue": "segundos", "vel": 60, "pivot": (300, 1000)}) + [
            T("segundos", (300, 1230), tam=70, color="#495057", cue="segundos"),
            T("÷ 3", (700, 940), tam=150, color=ROJO, cue="divide"),
            T("= km", (700, 1100), tam=110, color=AZUL, cue="kilómetros"),
            T("9 segundos = 3 km", (540, 1460), tam=82, color="#495057", cue="tormenta"),
        ],
    )

    e7 = Escena(
        "El lugar con más rayos del mundo es el lago de Maracaibo, en Venezuela. Allí, el relámpago del Catatumbo puede "
        "verse hasta doscientas sesenta noches al año.",
        [S(rect(0, 300, 1080, 1400)[0], ("lineal", (0, 300), (0, 1700), ["#0b132b", "#3a506b"]), capa=-3)]
        + nube(540, 700, 1.2) + rayo(400, 820, 330, 1250, cue="Catatumbo", seed=11)
        + rayo(680, 820, 760, 1250, cue="Catatumbo", delay=0.3, seed=12) + [
            S(rect(0, 1250, 1080, 450)[0], ("lineal", (0, 1250), (0, 1700), ["#1d3557", "#0b132b"]), capa=1,
              cue="lago"),
            T("Catatumbo · Venezuela", (540, 1380), tam=78, color="#ffffff", cue="Venezuela"),
            T("hasta 260 noches al año", (540, 1500), tam=72, color="#ffd60a", cue="sesenta"),
        ],
    )

    e8 = pregunta("¿Te dan miedo las tormentas, o te encanta verlas? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
