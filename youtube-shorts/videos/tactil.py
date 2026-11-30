"""¿Por qué la pantalla táctil no funciona con guantes?"""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "013-pantalla-tactil"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué el móvil NO funciona con guantes? 🧤📱",
    "Bajo el cristal hay una rejilla invisible con un poco de electricidad. Tu dedo conduce y le roba una pizca "
    "de carga: así sabe dónde tocas. Un guante normal es aislante… por eso no funciona. 🧤\n\n"
    "¿Te quitas el guante para contestar? Te leo 👇",
    ["pantalla táctil", "móvil", "smartphone", "electricidad", "cómo funciona"],
    "¿Por qué el móvil NO funciona con guantes? 🧤📱 Tu pantalla siente tu electricidad ⚡ 👇",
)
PIEL = "#f1c27d"
ICONOS = ["#ff6b6b", "#ffd166", "#06d6a0", "#118ab2", "#9b5de5", "#f77f00", "#4cc9f0", "#ef476f"]


def movil(cx, cy, esc=1.0, cue=None, capa=0, rejilla=False):
    w, d, h = 260 * esc, 500 * esc, 24 * esc
    it = Iso(cx - (w - d) / 2 * 0.866, cy - ((w + d) * 0.25 - h))
    top = it.arriba(0, 0, 0, w, d, h)
    pant = top(rect(14 * esc, 30 * esc, w - 28 * esc, d - 60 * esc, r=14 * esc))[0]
    els = [S(it.pts([(-15, -15, 0), (w + 25, -15, 0), (w + 25, d + 30, 0), (-15, d + 30, 0)]), "#000000",
             alfa=55, blur=18, capa=capa - 1, cue=cue)]
    els += it.caja(0, 0, 0, w, d, h, "#212529", cue=cue, capa=capa)
    els.append(S(pant, ("lineal", tuple(pant[0]), tuple(pant[len(pant) // 2]), ["#4361ee", "#7209b7"]), cue=cue,
                 capa=capa + 1))
    iconos = []
    for i in range(4):
        for j in range(3):
            iconos.append(top(rect((34 + j * 70) * esc, (60 + i * 80) * esc, 50 * esc, 50 * esc, r=12 * esc))[0])
    els.append(S(iconos, "#ffffff", alfa=60, cue=cue, capa=capa + 2))
    for k, ic in enumerate(iconos):
        els.append(S(ic, ICONOS[k % len(ICONOS)], cue=cue, capa=capa + 2, alfa=230))
    if rejilla:
        tr = []
        for i in range(1, 9):
            tr += top([np.array([(14 * esc, (30 + i * 49) * esc), (w - 14 * esc, (30 + i * 49) * esc)])])
        for j in range(1, 5):
            tr += top([np.array([((14 + j * 46) * esc, 30 * esc), ((14 + j * 46) * esc, d - 30 * esc)])])
        els.append(E(tr, color="#90e0ef", ancho=3, cue=cue, capa=capa + 3, alfa=180))
    return els, it, top


def dedo(x, y, s=1.0, cue=None, capa=20, guante=False, anim=None):
    """Dedo apuntando hacia abajo con la punta en (x, y)."""
    col = "#3d405b" if guante else PIEL
    forma = rect(x - 48 * s, y - 360 * s, 96 * s, 360 * s, r=48 * s)[0]
    palma = ell(x + 30 * s, y - 420 * s, 130 * s, 110 * s)
    nudillos = [ell(x + (60 + 62 * k) * s, y - 330 * s, 34 * s, 46 * s) for k in range(3)]
    els = [
        S(ell(x + 10, y + 6, 45 * s, 14 * s), "#000000", alfa=60, blur=8, cue=cue, capa=capa - 1, anim=anim),
        S([palma] + nudillos, ("lineal", (x - 100 * s, 0), (x + 200 * s, 0), [luz(col, 0.2), col, luz(col, -0.3)]),
          cue=cue, capa=capa, anim=anim),
        L([palma] + nudillos, cue=cue, capa=capa, anim=anim),
        S(forma, ("lineal", (x - 48 * s, 0), (x + 48 * s, 0), [luz(col, 0.3), col, luz(col, -0.3)]), cue=cue,
          capa=capa, anim=anim),
        L([forma], cue=cue, capa=capa + 1, anim=anim),
    ]
    if guante:
        els.append(E([np.array([(x - 48 * s, y - k * 30 * s - 100), (x + 48 * s, y - k * 30 * s - 100)])
                      for k in range(4)], color="#2b2d42", ancho=4, cue=cue, capa=capa + 1, anim=anim))
    else:
        uña = rect(x - 30 * s, y - 120 * s, 60 * s, 80 * s, r=28 * s)[0]
        els.append(S(uña, ("lineal", (0, y - 120 * s), (0, y - 40 * s), ["#ffe5d9", "#f4c7b8"]), cue=cue,
                     capa=capa + 1, anim=anim))
    return els


def escenas():
    m1, _, top1 = movil(540, 1150, 1.1)
    e1 = Escena(
        "¿Por qué la pantalla del móvil no funciona con guantes? Porque no te siente a ti: siente tu electricidad.",
        m1 + dedo(560, 1100, cue="guantes", guante=True) + [
            cruz(780, 900, tam=0.9, cue="funciona"),
            T("siente tu electricidad", (540, 560), tam=82, color="#f77f00", cue="electricidad"),
        ],
    )

    capas = []
    for k, (z, col, nombre) in enumerate([(0, "#212529", "pantalla"), (120, "#90e0ef", "rejilla"),
                                          (240, "#e0fbfc", "cristal")]):
        it = Iso(420, 1050 - z)
        capas += it.caja(0, 0, 0, 300, 420, 14, col, capa=k * 4, cue="cristal" if k == 2 else None)
        if k == 1:
            tp = it.arriba(0, 0, 0, 300, 420, 14)
            tr = []
            for i in range(1, 8):
                tr += tp([np.array([(0, i * 52), (300, i * 52)])])
            for j in range(1, 6):
                tr += tp([np.array([(j * 50, 0), (j * 50, 420)])])
            capas.append(E(tr, color="#0096c7", ancho=4, cue="rejilla", capa=k * 4 + 1))
        capas.append(T(nombre, (880, 1180 - z), tam=66, color="#495057", cue=nombre if k else "Bajo"))
    e2 = Escena(
        "Bajo el cristal hay una rejilla invisible de hilos transparentes, cargados con un poquito de electricidad.",
        capas + [T("⚡", (0, 0), tam=1)][:0] + [
            T("¡invisible!", (540, 520), tam=100, color="#0096c7", cue="invisible"),
        ],
    )

    m3, _, top3 = movil(540, 1150, 1.1, rejilla=True)
    punto = top3([np.array([(150.0, 250.0)])])[0][0]
    e3 = Escena(
        "Tu cuerpo conduce la electricidad. Al tocar, tu dedo roba una pizca de carga justo en ese punto.",
        m3 + dedo(punto[0], punto[1], cue="tocar") + [
            S(ell(punto[0], punto[1], 70, 40), "#ffd60a", alfa=170, blur=20, cue="roba", capa=19),
            T("¡una pizca de carga!", (540, 520), tam=88, color="#f77f00", cue="pizca"),
        ],
    )

    m4, _, top4 = movil(540, 1100, 1.1, rejilla=True)
    fila = top4([np.array([(14.0, 226.0), (272.0, 226.0)])])[0]
    col = top4([np.array([(152.0, 33.0), (152.0, 517.0)])])[0]
    e4 = Escena(
        "El móvil revisa la rejilla más de cien veces por segundo, y sabe exactamente qué fila y qué columna "
        "has tocado.",
        m4 + [
            E([fila], color=ROJO, ancho=16, cue="fila", capa=10),
            E([col], color=VERDE, ancho=16, cue="columna", capa=10),
            *esfera(*top4([np.array([(152.0, 226.0)])])[0][0], 18, "#ffd60a", cue="tocado", capa=11),
            T("+100 veces por segundo", (540, 520), tam=78, color="#495057", cue="cien"),
            T("fila 4 · columna 3", (540, 1500), tam=85, color=ROJO, cue="columna"),
        ],
    )

    m5, _, top5 = movil(540, 1150, 1.1, rejilla=True)
    p1 = top5([np.array([(60.0, 130.0)])])[0][0]
    p2 = top5([np.array([(215.0, 400.0)])])[0][0]
    e5 = Escena(
        "Por eso funciona con varios dedos a la vez: puede notar muchos puntos al mismo tiempo.",
        m5 + dedo(p1[0], p1[1], cue="varios", s=0.85) + dedo(p2[0], p2[1], cue="varios", s=0.85) + [
            S(ell(p1[0], p1[1], 55, 32), "#ffd60a", alfa=170, blur=18, cue="puntos", capa=19),
            S(ell(p2[0], p2[1], 55, 32), "#ffd60a", alfa=170, blur=18, cue="puntos", capa=19),
            T("varios dedos a la vez", (540, 520), tam=80, color=VERDE, cue="varios"),
        ],
    )

    m6, _, top6 = movil(540, 1150, 1.1)
    p6 = top6([np.array([(150.0, 250.0)])])[0][0]
    e6 = Escena(
        "Pero un guante normal es aislante: no deja pasar la electricidad, así que la pantalla no nota nada.",
        m6 + dedo(p6[0], p6[1], cue="guante", guante=True) + [
            T("aislante", (540, 520), tam=110, color=ROJO, cue="aislante"),
            cruz(800, 880, tam=0.9, cue="nada"),
            T("guantes táctiles: hilos conductores", (540, 1500), tam=62, color=VERDE, cue="nada", delay=0.6),
        ],
    )

    m7, _, top7 = movil(620, 1200, 1.0)
    salchicha = rect(160, 760, 120, 380, r=60)[0]
    e7 = Escena(
        "Dato curioso: en un invierno muy frío en Corea del Sur, se hizo famoso usar salchichas para manejar "
        "el móvil sin quitarse los guantes.",
        m7 + [
            S(salchicha, ("lineal", (160, 0), (280, 0), ["#ffb4a2", "#e5989b", "#b5838d"]), cue="salchichas",
              capa=20),
            L([salchicha], cue="salchichas", capa=21),
            T("Corea del Sur", (540, 520), tam=95, color=AZUL, cue="Corea"),
            T("¡con una salchicha!", (540, 640), tam=85, color=ROJO, cue="salchichas"),
        ],
    )

    e8 = pregunta("¿Tienes guantes táctiles, o te quitas el guante para contestar? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
