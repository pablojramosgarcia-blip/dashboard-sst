"""¿Cómo vuela un avión de 400 toneladas?"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "017-como-vuela-avion"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Cómo vuela un avión de 400 TONELADAS? ✈️",
    "El ala, curvada e inclinada, hace que arriba haya menos presión y desvía muchísimo aire hacia abajo: el aire "
    "empuja al avión hacia arriba. Y el primer vuelo de los Wright fue más corto que las alas de un jumbo. ✈️\n\n"
    "¿Te da miedo volar? Te leo 👇",
    ["aviones", "cómo vuela un avión", "física", "aviación", "curiosidades"],
    "¿Cómo vuela un avión de 400 TONELADAS? ✈️ No flota: empuja el aire 👇",
)
CIELO = "#bde0fe"


def avion(cx, cy, s=1.0, cue=None, capa=0, anim=None):
    k = s
    fus = rect(cx - 400 * k, cy - 55 * k, 800 * k, 110 * k, r=55 * k)[0]
    morro = curva([(cx + 330 * k, cy - 55 * k), (cx + 420 * k, cy - 35 * k), (cx + 455 * k, cy + 5 * k),
                   (cx + 420 * k, cy + 45 * k), (cx + 330 * k, cy + 55 * k)])[0]
    cola = np.array([(cx - 330 * k, cy - 50 * k), (cx - 400 * k, cy - 220 * k), (cx - 330 * k, cy - 220 * k),
                     (cx - 220 * k, cy - 50 * k)])
    estab = np.array([(cx - 380 * k, cy - 20 * k), (cx - 300 * k, cy - 20 * k), (cx - 360 * k, cy + 30 * k),
                      (cx - 420 * k, cy + 30 * k)])
    ala = np.array([(cx - 60 * k, cy + 10 * k), (cx + 90 * k, cy + 10 * k), (cx - 30 * k, cy + 190 * k),
                    (cx - 130 * k, cy + 190 * k)])
    motor = rect(cx - 20 * k, cy + 80 * k, 150 * k, 60 * k, r=30 * k)[0]
    ventanas = [ell(cx + x * k, cy - 15 * k, 9 * k, 11 * k) for x in range(-270, 300, 34)]
    cabina = np.array([(cx + 370 * k, cy - 30 * k), (cx + 410 * k, cy - 25 * k), (cx + 418 * k, cy - 8 * k),
                       (cx + 372 * k, cy - 10 * k)])
    els = [
        S(estab, ("lineal", (0, cy - 20 * k), (0, cy + 30 * k), ["#ced4da", "#868e96"]), cue=cue, capa=capa,
          anim=anim),
        S(cola, ("lineal", (cx - 400 * k, 0), (cx - 220 * k, 0), ["#1d4ed8", "#3a86ff"]), cue=cue, capa=capa,
          anim=anim),
        S(np.vstack([fus, morro]), ("lineal", (0, cy - 55 * k), (0, cy + 55 * k), ["#ffffff", "#f1f3f5", "#adb5bd"]),
          cue=cue, capa=capa + 1, anim=anim),
        S(rect(cx - 400 * k, cy + 18 * k, 800 * k, 14 * k)[0], "#3a86ff", cue=cue, capa=capa + 2, anim=anim),
        S(ventanas, "#264653", cue=cue, capa=capa + 2, anim=anim),
        S(cabina, "#264653", cue=cue, capa=capa + 2, anim=anim),
        S(ala, ("lineal", (0, cy), (0, cy + 190 * k), ["#dee2e6", "#868e96"]), cue=cue, capa=capa + 3, anim=anim),
        S(motor, ("lineal", (0, cy + 80 * k), (0, cy + 140 * k), ["#f8f9fa", "#868e96"]), cue=cue, capa=capa + 4,
          anim=anim),
        S(ell(cx + 128 * k, cy + 110 * k, 10 * k, 28 * k), "#343a40", cue=cue, capa=capa + 5, anim=anim),
        L([np.vstack([fus, morro]), cola, ala, motor], cue=cue, capa=capa + 6, anim=anim),
    ]
    return els


def perfil(cx, cy, cuerda=760, ang=6.0, m=0.04, p=0.4, t=0.13):
    """Perfil alar NACA (4 dígitos), girado 'ang' grados."""
    x = (1 - np.cos(np.linspace(0, math.pi, 80))) / 2
    yt = 5 * t * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1015 * x ** 4)
    yc = np.where(x < p, m / p ** 2 * (2 * p * x - x ** 2), m / (1 - p) ** 2 * ((1 - 2 * p) + 2 * p * x - x ** 2))
    sup = np.c_[x, yc + yt]
    inf = np.c_[x, yc - yt]
    pts = np.vstack([sup, inf[::-1]]) - np.array([0.35, 0])
    a = math.radians(ang)
    rot = np.c_[pts[:, 0] * math.cos(a) + pts[:, 1] * math.sin(a), -pts[:, 0] * math.sin(a) + pts[:, 1] * math.cos(a)]
    return np.c_[cx + rot[:, 0] * cuerda, cy - rot[:, 1] * cuerda]


def ala_corte(cx, cy, cue=None, capa=2):
    pf = perfil(cx, cy)
    return [
        S(pf + np.array([10, 18]), "#000000", alfa=40, blur=16, cue=cue, capa=capa - 1),
        S(pf, ("lineal", (0, cy - 80), (0, cy + 60), ["#f8f9fa", "#ced4da", "#868e96"]), cue=cue, capa=capa),
        L([np.vstack([pf, pf[:1]])], cue=cue, capa=capa + 1),
    ]


def corrientes(cx, cy, cue=None, capa=1):
    tr = []
    for k, off in enumerate((-70, -130, -200)):
        tr += curva([(cx - 520, cy + off + 20), (cx - 300, cy + off - 5), (cx - 120, cy + off - 60 - 15 * (3 - k)),
                     (cx + 150, cy + off - 30), (cx + 420, cy + off + 40), (cx + 540, cy + off + 70)])
    for k, off in enumerate((80, 150, 220)):
        tr += curva([(cx - 520, cy + off), (cx - 250, cy + off + 10), (cx, cy + off + 20), (cx + 300, cy + off + 50),
                     (cx + 540, cy + off + 90)])
    return [E(tr, color="#4ea8de", ancho=5, cue=cue, capa=capa, alfa=200)]


def escenas():
    e1 = Escena(
        "¿Cómo puede volar un avión de cuatrocientas toneladas? No flota en el aire: lo empuja hacia abajo.",
        avion(540, 1000, 1.05) + [
            T("400 toneladas", (540, 560), tam=120, color=ROJO, cue="toneladas"),
            T("¿cómo vuela?", (540, 1440), tam=110, color=AZUL, cue="volar"),
        ],
    )

    vel = []
    for y in (880, 960, 1040, 1120):
        vel += linea((80, y), (200, y))
    e2 = Escena(
        "Los motores lo empujan hacia delante a toda velocidad. Para despegar, necesita ir a unos doscientos "
        "cincuenta kilómetros por hora, o más.",
        avion(580, 1000, 0.95) + [
            E(vel, color="#adb5bd", ancho=8, cue="velocidad", capa=10),
            E(flecha((640, 1180), (920, 1180), cabeza=32), color=ROJO, ancho=12, cue="motores", capa=10),
            T("empuje", (780, 1260), tam=72, color=ROJO, cue="motores"),
            T("250 km/h", (540, 560), tam=150, color=AZUL, cue="cincuenta"),
        ],
    )

    e3 = Escena(
        "La clave está en el ala. Visto de lado, tiene una forma curvada, y va un poco inclinada hacia arriba.",
        ala_corte(470, 1000, cue="ala") + [
            T("el ala, de lado", (540, 560), tam=100, color="#495057", cue="ala"),
            E(arco(250, 1010, 140, -20, 0), color=ROJO, ancho=6, cue="inclinada", capa=10),
            E([np.array([(120, 1010), (420, 1010)])], color="#adb5bd", ancho=4, cue="inclinada", capa=9),
            T("inclinada", (250, 1110), tam=66, color=ROJO, cue="inclinada"),
        ],
    )

    e4 = Escena(
        "Al pasar, el aire de arriba va más rápido, y su presión baja. Y el de abajo empuja con más fuerza.",
        ala_corte(470, 1000) + corrientes(540, 1000, cue="aire") + [
            T("– presión", (540, 640), tam=95, color=AZUL, cue="presión"),
            T("+ presión", (540, 1360), tam=95, color=ROJO, cue="empuja"),
            E(flecha((300, 1290), (300, 1110), cabeza=26) + flecha((540, 1300), (540, 1110), cabeza=26)
              + flecha((780, 1290), (780, 1110), cabeza=26), color=ROJO, ancho=8, cue="fuerza", capa=10),
        ],
    )

    abajo = []
    for x in (700, 800, 900):
        abajo += flecha((x, 1120), (x + 60, 1330), cabeza=26)
    e5 = Escena(
        "Además, el ala desvía muchísimo aire hacia abajo. Y al empujar el aire hacia abajo, el aire empuja al "
        "avión hacia arriba.",
        ala_corte(470, 1000) + corrientes(540, 1000) + [
            E(abajo, color="#4ea8de", ancho=10, cue="desvía", capa=10),
            E(flecha((540, 900), (540, 560), cabeza=44), color=VERDE, ancho=22, cue="arriba", capa=12),
            T("¡sustentación!", (540, 470), tam=95, color=VERDE, cue="arriba", delay=0.3),
        ],
    )

    e6 = Escena(
        "Mientras vaya lo bastante rápido, esa fuerza es mayor que su peso. Y vuela.",
        avion(540, 1000, 0.9) + [
            E(flecha((540, 900), (540, 600), cabeza=40), color=VERDE, ancho=18, cue="fuerza", capa=12),
            T("sustentación", (790, 660), tam=66, color=VERDE, cue="fuerza"),
            E(flecha((540, 1120), (540, 1330), cabeza=36), color=ROJO, ancho=14, cue="peso", capa=12),
            T("peso", (700, 1300), tam=66, color=ROJO, cue="peso"),
            T("¡y vuela!", (540, 1480), tam=120, color=AZUL, cue="vuela"),
        ],
    )

    wright = [
        S(rect(140, 1180, 300, 18, r=6)[0], "#d4a373", cue="Wright", capa=2),
        S(rect(140, 1260, 300, 18, r=6)[0], "#d4a373", cue="Wright", capa=2),
        E([np.array([(x, 1190), (x, 1270)]) for x in (160, 240, 330, 420)], color="#7f5539", ancho=5, cue="Wright",
          capa=3),
    ]
    e7 = Escena(
        "Dato curioso: el primer vuelo de los hermanos Wright, en mil novecientos tres, recorrió treinta y siete "
        "metros. Menos de lo que miden, de punta a punta, las alas de un avión jumbo.",
        wright + [
            T("1903", (540, 520), tam=140, color=ROJO, cue="tres"),
            E(flecha((140, 1340), (672, 1340), cabeza=22, doble=True), color=ROJO, ancho=6, cue="treinta", capa=5),
            T("37 m", (406, 1410), tam=82, color=ROJO, cue="treinta"),
            S(np.array([(80, 820), (1000, 820), (720, 900), (360, 900)]), ("lineal", (0, 820), (0, 900),
                                                                          ["#dee2e6", "#868e96"]), cue="jumbo", capa=2),
            S(rect(470, 760, 140, 200, r=60)[0], ("lineal", (470, 0), (610, 0), ["#ffffff", "#adb5bd"]), cue="jumbo",
              capa=3),
            E(flecha((80, 720), (1000, 720), cabeza=24, doble=True), color=AZUL, ancho=6, cue="alas", capa=5),
            T("64 m", (540, 660), tam=82, color=AZUL, cue="alas"),
        ],
    )

    e8 = pregunta("¿A ti te da miedo volar, o te encanta? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
