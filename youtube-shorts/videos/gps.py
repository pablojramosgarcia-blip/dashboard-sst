"""Cómo funciona el GPS y por qué necesita la relatividad de Einstein."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta, reloj)

SLUG = "005-gps-einstein"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Tu GPS no funcionaría sin Einstein 🤯🛰️",
    "Tu móvil sabe dónde estás midiendo cuánto tardan en llegar las señales de los satélites. Pero sus "
    "relojes van 38 millonésimas de segundo más rápido cada día… y sin la relatividad de Einstein el GPS "
    "fallaría unos 10 km diarios. 🛰️\n\n¿Sabías que el GPS funciona sin internet? Te leo 👇",
    ["gps", "einstein", "relatividad", "satélites", "cómo funciona", "física"],
    "Tu GPS no funcionaría sin Einstein 🤯🛰️ ¿Sabías que funciona sin internet? 👇",
)
DORADO = "#e9c46a"


def einstein(cx, cy, r, cue=None, capa=0):
    th = np.linspace(0, 2 * np.pi, 120)
    rr = r * (1.32 + 0.14 * np.sin(9 * th) + 0.06 * np.sin(17 * th))
    pelo = np.c_[cx + rr * np.cos(th), cy - r * 0.12 + rr * 0.95 * np.sin(th)]
    mech = []
    for a in range(200, 345, 18):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        mech += curva([(cx + r * 1.05 * c, cy + r * 1.0 * s), (cx + r * 1.35 * c + 10, cy + r * 1.3 * s),
                       (cx + r * 1.5 * c, cy + r * 1.45 * s - 10)])
    bigote = curva([(cx - r * 0.42, cy + r * 0.38), (cx - r * 0.2, cy + r * 0.22), (cx, cy + r * 0.27),
                    (cx + r * 0.2, cy + r * 0.22), (cx + r * 0.42, cy + r * 0.38), (cx, cy + r * 0.42),
                    (cx - r * 0.42, cy + r * 0.38)])[0]
    return [
        S(pelo, ("radial", (cx - r * 0.3, cy - r * 0.6), r * 1.8, ["#ffffff", "#dee2e6", "#adb5bd"]), cue=cue,
          capa=capa),
        L([np.vstack([pelo, pelo[:1]])] + mech, cue=cue, capa=capa, color="#868e96", ancho=4, vel=3600),
        *esfera(cx, cy, r, "#f1c27d", cue=cue, capa=capa + 1),
        S(bigote, ("lineal", (0, cy + r * 0.2), (0, cy + r * 0.45), ["#ffffff", "#ced4da"]), cue=cue,
          capa=capa + 2),
        S([ell(cx - r * 0.55, cy + r * 0.12, r * 0.16, r * 0.1), ell(cx + r * 0.55, cy + r * 0.12, r * 0.16, r * 0.1)],
          "#ff8fa3", alfa=150, blur=r * 0.04, cue=cue, capa=capa + 2),
        L([bigote] + arco(cx - r * 0.33, cy - r * 0.02, r * 0.13, 200, 340) + arco(cx + r * 0.33, cy - r * 0.02,
                                                                                   r * 0.13, 200, 340)
          + arco(cx, cy + r * 0.32, r * 0.3, 30, 150)
          + curva([(cx - r * 0.58, cy - r * 0.32), (cx - r * 0.35, cy - r * 0.45), (cx - r * 0.12, cy - r * 0.36)])
          + curva([(cx + r * 0.12, cy - r * 0.36), (cx + r * 0.35, cy - r * 0.45), (cx + r * 0.58, cy - r * 0.32)]),
          cue=cue, capa=capa + 3, ancho=6),
    ]


def satelite(cx, cy, s=1.0, cue=None, capa=0, anim=None):
    iso = Iso(cx - 30 * s * 0.0, cy + 10 * s, esc=s)
    els = []
    els += iso.caja(-200, 15, 10, 170, 10, 45, "#3a6ea5", cue=cue, capa=capa, anim=anim,
                    colores=("#7fb3e8", "#2f5f99", "#1d3f6e"))
    els += iso.caja(-30, -30, 0, 60, 60, 65, DORADO, cue=cue, capa=capa + 1, anim=anim)
    els += iso.caja(40, 15, 10, 170, 10, 45, "#3a6ea5", cue=cue, capa=capa + 2, anim=anim,
                    colores=("#7fb3e8", "#2f5f99", "#1d3f6e"))
    tope = iso.p(0, 0, 65)
    els.append(L([np.array([tope, (tope[0], tope[1] - 35 * s)])], cue=cue, capa=capa + 3, anim=anim, ancho=5))
    els += esfera(tope[0], tope[1] - 40 * s, 9 * s, ROJO, cue=cue, capa=capa + 3, anim=anim, borde=False)
    return els


def telefono(cx, cy, esc=1.0, cue=None, capa=0, pin=True):
    w, d, h = 210 * esc, 400 * esc, 22 * esc
    iso = Iso(cx - (w - d) / 2 * 0.866, cy - ((w + d) * 0.25 - h))
    top = iso.arriba(0, 0, 0, w, d, h)
    pantalla = top(rect(14 * esc, 26 * esc, w - 28 * esc, d - 52 * esc, r=10 * esc))[0]
    els = [S(iso.pts([(-10, -10, 0), (w + 20, -10, 0), (w + 20, d + 25, 0), (-10, d + 25, 0)]), "#000000",
             alfa=55, blur=16, capa=capa - 1, cue=cue)]
    els += iso.caja(0, 0, 0, w, d, h, "#343a40", cue=cue, capa=capa)
    els.append(S(pantalla, ("lineal", tuple(pantalla[0]), tuple(pantalla[len(pantalla) // 2]),
                            ["#d8f3dc", "#b7e4c7"]), cue=cue, capa=capa + 1))
    calles = (top([np.array([(14 * esc, 120 * esc), (w - 14 * esc, 160 * esc)])])
              + top([np.array([(80 * esc, 26 * esc), (110 * esc, d - 26 * esc)])])
              + top([np.array([(14 * esc, 280 * esc), (w - 14 * esc, 250 * esc)])]))
    els.append(E(calles, color="#ffffff", ancho=10 * esc, cue=cue, capa=capa + 2, temb=0.5))
    els.append(E(top([np.array([(140 * esc, 26 * esc), (170 * esc, 200 * esc), (150 * esc, d - 26 * esc)])]),
                 color="#74c0fc", ancho=12 * esc, cue=cue, capa=capa + 2, temb=0.5))
    if pin:
        c = top([np.array([(100.0 * esc, 200.0 * esc)])])[0][0]
        els += chincheta(c[0], c[1], 0.8 * esc, cue=cue, capa=capa + 5)
    return els


def chincheta(x, y, s=1.0, cue=None, capa=0, color=ROJO, anim=None):
    """Marcador de mapa con la punta en (x, y)."""
    gota = curva([(x, y), (x - 38 * s, y - 70 * s), (x - 42 * s, y - 110 * s), (x, y - 150 * s),
                  (x + 42 * s, y - 110 * s), (x + 38 * s, y - 70 * s), (x, y)])[0]
    return [
        S(ell(x, y, 26 * s, 9 * s), "#000000", alfa=70, blur=6, capa=capa - 1, cue=cue, anim=anim),
        S(gota, ("radial", (x - 15 * s, y - 120 * s), 110 * s, [luz(color, 0.4), color, luz(color, -0.4)]), cue=cue,
          capa=capa, anim=anim),
        S(ell(x, y - 108 * s, 16 * s, 16 * s), "#ffffff", cue=cue, capa=capa + 1, anim=anim),
        L([gota], cue=cue, capa=capa + 1, anim=anim, ancho=5),
    ]


def tierra(cx, cy, r, cue=None, capa=0):
    conts = [
        curva([(cx - 0.6 * r, cy - 0.5 * r), (cx - 0.2 * r, cy - 0.65 * r), (cx + 0.05 * r, cy - 0.35 * r),
               (cx - 0.15 * r, cy - 0.05 * r), (cx - 0.5 * r, cy - 0.1 * r), (cx - 0.6 * r, cy - 0.5 * r)])[0],
        curva([(cx + 0.2 * r, cy + 0.05 * r), (cx + 0.6 * r, cy - 0.1 * r), (cx + 0.75 * r, cy + 0.3 * r),
               (cx + 0.4 * r, cy + 0.65 * r), (cx + 0.15 * r, cy + 0.4 * r), (cx + 0.2 * r, cy + 0.05 * r)])[0],
        curva([(cx - 0.45 * r, cy + 0.35 * r), (cx - 0.2 * r, cy + 0.3 * r), (cx - 0.15 * r, cy + 0.6 * r),
               (cx - 0.4 * r, cy + 0.7 * r), (cx - 0.45 * r, cy + 0.35 * r)])[0],
    ]
    els = esfera(cx, cy, r, "#3a86ff", cue=cue, capa=capa, brillo=False)
    els.insert(1, S(conts, ("radial", (cx - 0.3 * r, cy - 0.3 * r), r * 1.4, ["#95d5b2", "#52b788", "#1b4332"]),
                    cue=cue, capa=capa))
    els.append(S(ell(cx - r * 0.35, cy - r * 0.45, r * 0.3, r * 0.16, rot=-30), "#ffffff", alfa=110, blur=8,
                 cue=cue, capa=capa))
    return els


def escenas():
    # 1 · gancho
    e1 = Escena(
        "Tu móvil sabe dónde estás en todo momento. Y para conseguirlo, necesita la teoría de Einstein.",
        [
            *telefono(420, 1150, esc=1.25),
            *einstein(790, 700, 95, cue="Einstein"),
            T("E = mc²", (790, 905), tam=110, color=ROJO, cue="teoría"),
        ],
    )

    # 2 · satélites alrededor de la Tierra
    orbita = []
    for i, f in enumerate((200, 330, 60)):
        a = {"tipo": "orbita", "cue": "vueltas", "rx": 420, "ry": 140, "vel": 28, "fase": f}
        x, y = 540 + 420 * math.cos(math.radians(f)), 1050 + 140 * math.sin(math.radians(f))
        orbita += satelite(x, y, 0.55, cue="satélites", capa=10, anim=a)
    e2 = Escena(
        "A unos veinte mil kilómetros de altura, hay una red de satélites dando vueltas alrededor de la Tierra.",
        [
            *tierra(540, 1050, 230, cue="altura"),
            E([np.vstack([[(540 + 420 * math.cos(t), 1050 + 140 * math.sin(t)) for t in np.linspace(0, 6.3, 90)]])],
              color="#adb5bd", ancho=4, cue="red", capa=5),
            *orbita,
            E(flecha((600, 830), (860, 650), cabeza=26, doble=True), color=ROJO, ancho=6, cue="kilómetros"),
            T("20.000 km", (790, 560), tam=95, color=ROJO, cue="kilómetros"),
        ],
    )

    # 3 · reloj atómico y señal
    burb = ell(345, 1270, 300, 100)
    e3 = Escena(
        "Cada satélite lleva un reloj atómico, y envía sin parar una señal que dice: "
        "soy este satélite, y esta es mi hora exacta.",
        [
            *satelite(560, 760, 1.7),
            *reloj(830, 1080, 115, h=12, m=0, cue="reloj",
                   anim_agujas={"tipo": "girar", "cue": "reloj", "vel": 30, "pivot": (830, 1080)}),
            T("reloj atómico", (830, 1290), tam=70, cue="atómico"),
            E(arco(470, 900, 70, 100, 170) + arco(470, 900, 120, 100, 170) + arco(470, 900, 170, 100, 170),
              color=ROJO, ancho=7, cue="señal"),
            S(burb, "#000000", alfa=40, blur=16, capa=-1, cue="dice"),
            S([burb, np.array([(420, 1190), (470, 1120), (480, 1200)])], "#ffffff", cue="dice", capa=2),
            L([burb], cue="dice", capa=3),
            T("¡Son las 12:00:00,000!", (345, 1285), tam=56, color=AZUL, cue="hora"),
        ],
    )

    # 4 · distancia por el tiempo de llegada
    sats = [(200, 620), (540, 520), (880, 620)]
    rayos = []
    for x, y in sats:
        for k in np.linspace(0.08, 0.86, 9):
            p0 = (x + (540 - x) * k, y + 40 + (1280 - y - 40) * k)
            p1 = (x + (540 - x) * (k + 0.05), y + 40 + (1280 - y - 40) * (k + 0.05))
            rayos.append(np.array([p0, p1]))
    e4 = Escena(
        "Tu móvil recibe esas señales. Y como viajan a la velocidad de la luz, calcula a qué distancia "
        "está cada satélite, según lo que tardan en llegar.",
        [
            *telefono(540, 1360, esc=0.9),
            *[x for (sx, sy) in sats for x in satelite(sx, sy, 0.6, cue="señales")],
            E(rayos, color=ROJO, ancho=6, cue="recibe", vel=3000),
            T("velocidad de la luz", (235, 1150), tam=62, color=ROJO, cue="velocidad"),
            T("300.000 km/s", (850, 1150), tam=66, color="#495057", cue="luz"),
            T("¿cuánto tarda?", (540, 1560), tam=72, color=AZUL, cue="tardan"),
        ],
    )

    # 5 · trilateración
    P = (540, 1010)
    centros = [((380, 880), "#e63946"), ((720, 860), "#3a86ff"), ((560, 1220), "#2a9d8f")]
    circ = []
    for (c, col) in centros:
        r = math.dist(c, P)
        circ.append(S(ell(c[0], c[1], r, r), col, alfa=45, cue="distancia", capa=1))
        circ.append(E(circulo(c[0], c[1], r), color=col, ancho=6, cue="distancia", capa=2))
        circ += esfera(c[0], c[1], 14, col, cue="distancia", capa=3, borde=False)
    e5 = Escena(
        "Con la distancia a cuatro satélites, sabe exactamente dónde estás. Y no necesita internet: solo escucha.",
        circ + [
            *chincheta(P[0], P[1], 0.9, cue="exactamente", capa=10),
            T("¡AQUÍ!", (760, 1060), tam=95, color=ROJO, cue="estás"),
            E(arco(450, 1580, 40, 225, 315) + arco(450, 1580, 80, 225, 315) + arco(450, 1580, 120, 225, 315),
              color="#868e96", ancho=10, cue="internet"),
            cruz(450, 1510, tam=0.8, cue="internet", delay=0.4),
            T("sin internet", (720, 1520), tam=78, color="#495057", cue="internet", delay=0.3),
        ],
    )

    # 6 · Einstein: relojes más rápidos
    e6 = Escena(
        "Pero aquí entra Einstein. Los relojes de los satélites van más rápido que los de la Tierra: "
        "unas treinta y ocho millonésimas de segundo cada día.",
        [
            *einstein(540, 640, 95, cue="Einstein"),
            *reloj(290, 1110, 120, h=10, m=10, cue="relojes", borde_color="#2a9d8f",
                   anim_agujas={"tipo": "girar", "cue": "relojes", "vel": 20, "pivot": (290, 1110)}),
            *reloj(790, 1110, 120, h=10, m=10, cue="satélites", borde_color="#e63946",
                   anim_agujas={"tipo": "girar", "cue": "satélites", "vel": 40, "pivot": (790, 1110)}),
            T("Tierra", (290, 1320), tam=72, color=VERDE, cue="Tierra"),
            T("Satélite", (790, 1320), tam=72, color=ROJO, cue="satélites"),
            T("¡más rápido!", (790, 920), tam=70, color=ROJO, cue="rápido"),
            T("+0,000038 s cada día", (540, 1460), tam=80, color=ROJO, cue="millonésimas"),
        ],
    )

    # 7 · sin corregir: 10 km de error
    im = Iso(560, 900)
    top = im.arriba(0, 0, 0, 520, 480, 18)
    carreteras = (top([np.array([(0, 140), (520, 200)])]) + top([np.array([(180, 0), (240, 480)])])
                  + top([np.array([(0, 380), (520, 330)])]) + top([np.array([(400, 0), (380, 480)])]))
    a = top([np.array([(210.0, 170.0)])])[0][0]
    b = top([np.array([(440.0, 400.0)])])[0][0]
    e7 = Escena(
        "Parece nada, pero sin corregirlo, el GPS se equivocaría unos diez kilómetros cada día.",
        [
            S(im.pts([(-20, -20, 0), (550, -20, 0), (550, 510, 0), (-20, 510, 0)]), "#000000", alfa=50, blur=22,
              capa=-5),
            *im.caja(0, 0, 0, 520, 480, 18, "#95d5b2", colores=("#b7e4c7", "#74c69d", "#40916c")),
            E(carreteras, color="#ffffff", ancho=16, temb=0.5, capa=2),
            *chincheta(a[0], a[1], 0.8, capa=5, color=VERDE),
            *chincheta(b[0], b[1], 0.8, cue="equivocaría", capa=5),
            E(flecha((a[0] + 20, a[1] + 10), (b[0] - 25, b[1] - 15), cabeza=26), color=ROJO, ancho=7,
              cue="equivocaría", delay=0.2, capa=8),
            T("¡10 km!", (800, 1440), tam=120, color=ROJO, cue="diez"),
            cruz(b[0], b[1] - 60, tam=0.7, cue="día"),
        ],
    )

    # 8 · gracias a Einstein
    e8 = Escena(
        "Por eso, los satélites ajustan sus relojes usando la relatividad. Gracias a Einstein, no te pierdes.",
        [
            *einstein(540, 760, 120, cue="relatividad"),
            T("¡Gracias, Einstein!", (540, 1060), tam=100, color=ROJO, cue="Gracias"),
            *telefono(540, 1380, esc=0.85, cue="pierdes"),
            check(830, 1330, tam=1.2, cue="pierdes", delay=0.5),
        ],
    )

    e9 = pregunta("¿Sabías que el GPS de tu móvil funciona sin internet? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, cta()]
