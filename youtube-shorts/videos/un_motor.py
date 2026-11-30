"""¿Qué pasa si a un avión se le apaga un motor en pleno vuelo?"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, flecha_curva, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)
from videos.avion import avion

REALISTA = True
SLUG = "018-avion-un-motor"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Y si a un avión se le APAGA un motor? ✈️😱",
    "Los aviones de dos motores pueden volar, e incluso despegar, con uno solo. Y si fallan los dos, planean: "
    "desde 10 km de altura recorren más de 100 km. Así aterrizó un avión en el río Hudson en 2009. ✈️\n\n"
    "¿Sabías que un avión puede planear? Te leo 👇",
    ["aviones", "motor", "aviación", "seguridad aérea", "curiosidades"],
    "¿Y si a un avión se le APAGA un motor? ✈️😱 Spoiler: no se cae 👇",
)


def avion_arriba(cx, cy, s=1.0, cue=None, izq_on=True, der_on=True):
    k = s
    fus = rect(cx - 45 * k, cy - 380 * k, 90 * k, 760 * k, r=45 * k)[0]
    alas = np.array([(cx - 40 * k, cy - 60 * k), (cx - 420 * k, cy + 120 * k), (cx - 420 * k, cy + 170 * k),
                     (cx - 40 * k, cy + 60 * k), (cx + 40 * k, cy + 60 * k), (cx + 420 * k, cy + 170 * k),
                     (cx + 420 * k, cy + 120 * k), (cx + 40 * k, cy - 60 * k)])
    cola = np.array([(cx - 30 * k, cy + 300 * k), (cx - 170 * k, cy + 380 * k), (cx - 170 * k, cy + 410 * k),
                     (cx, cy + 370 * k), (cx + 170 * k, cy + 410 * k), (cx + 170 * k, cy + 380 * k),
                     (cx + 30 * k, cy + 300 * k)])
    els = [
        S(alas + np.array([30, 40]), "#000000", alfa=35, blur=20, cue=cue, capa=-1),
        S(alas, ("lineal", (0, cy - 60 * k), (0, cy + 170 * k), ["#f1f3f5", "#adb5bd"]), cue=cue, capa=1),
        S(cola, "#ced4da", cue=cue, capa=1),
        S(fus, ("lineal", (cx - 45 * k, 0), (cx + 45 * k, 0), ["#adb5bd", "#ffffff", "#adb5bd"]), cue=cue, capa=2),
        S(rect(cx - 25 * k, cy - 360 * k, 50 * k, 40 * k, r=16 * k)[0], "#264653", cue=cue, capa=3),
        L([fus, alas, cola], cue=cue, capa=4),
    ]
    for lado, on in ((-1, izq_on), (1, der_on)):
        x = cx + lado * 210 * k
        motor = rect(x - 30 * k, cy - 10 * k, 60 * k, 130 * k, r=26 * k)[0]
        els.append(S(motor, ("lineal", (x - 30 * k, 0), (x + 30 * k, 0),
                             ["#e9ecef", "#868e96"] if on else ["#868e96", "#495057"]), cue=cue, capa=5))
        els.append(L([motor], cue=cue, capa=6))
        if on:
            els.append(E(linea((x - 15 * k, cy + 140 * k), (x - 15 * k, cy + 260 * k))
                         + linea((x + 15 * k, cy + 140 * k), (x + 15 * k, cy + 260 * k)), color="#4ea8de", ancho=7,
                         cue=cue, capa=6))
    return els


def escenas():
    e1 = Escena(
        "¿Qué pasa si a un avión se le apaga un motor en pleno vuelo? Spoiler: no se cae.",
        avion(540, 1000, 1.0) + [
            S(ell(668, 1110, 40, 40), "#212529", alfa=120, blur=14, cue="apaga", capa=9),
            T("¿un motor apagado?", (540, 560), tam=95, color=ROJO, cue="motor"),
            T("¡no se cae!", (540, 1440), tam=120, color=VERDE, cue="cae"),
        ],
    )

    e2 = Escena(
        "Los aviones de dos motores están diseñados para volar, e incluso despegar, con uno solo.",
        avion_arriba(540, 1020, 1.0, der_on=False) + [
            cruz(750, 1100, tam=0.6, cue="solo"),
            check(200, 760, tam=0.9, cue="volar"),
            T("con un solo motor", (540, 520), tam=95, color=VERDE, cue="solo"),
        ],
    )

    motor = rect(300, 800, 480, 300, r=150)[0]
    e3 = Escena(
        "Cada motor es tan potente, que puede llevar el avión entero él solito.",
        [
            S(motor + np.array([16, 26]), "#000000", alfa=40, blur=20, capa=-1, cue="motor"),
            S(motor, ("lineal", (0, 800), (0, 1100), ["#f8f9fa", "#adb5bd", "#6c757d"]), capa=1, cue="motor"),
            S(ell(320, 950, 70, 145), ("radial", (310, 930), 150, ["#6c757d", "#212529"]), capa=2, cue="motor"),
            E([np.array([(320, 950), (320 + 60 * math.cos(a), 950 + 130 * math.sin(a))])
               for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)], color="#adb5bd", ancho=5, capa=3,
              cue="motor", anim={"tipo": "girar", "cue": "potente", "vel": 400, "pivot": (320, 950)}),
            L([motor], capa=4, cue="motor"),
            T("100%", (540, 560), tam=150, color=VERDE, cue="potente"),
            T("¡él solito!", (540, 1380), tam=110, color=AZUL, cue="solito"),
        ],
    )

    mar = rect(80, 700, 920, 700, r=40)[0]
    ruta = [(220, 1100), (420, 880), (660, 860), (860, 1080)]
    e4 = Escena(
        "Hay aviones de dos motores que cruzan océanos. Están preparados para volar horas con un solo motor, "
        "hasta el aeropuerto más cercano.",
        [
            S(mar, ("lineal", (0, 700), (0, 1400), ["#90e0ef", "#0077b6"]), capa=0, cue="océanos"),
            S(curva([(80, 760), (220, 800), (260, 1000), (200, 1250), (80, 1350)])[0], "#95d5b2", capa=1,
              cue="océanos"),
            S(curva([(1000, 780), (880, 830), (820, 1050), (900, 1300), (1000, 1360)])[0], "#95d5b2", capa=1,
              cue="océanos"),
            E(flecha_curva(ruta, cabeza=26), color=ROJO, ancho=8, cue="cruzan", capa=3),
            *[x for c in [(500, 1180), (720, 820)] for x in esfera(c[0], c[1], 16, "#ffd60a", cue="aeropuerto",
                                                                  capa=4, borde=False)],
            E(circulo(500, 1180, 190) + circulo(720, 820, 110), color="#ffd60a", ancho=5, cue="aeropuerto", capa=3,
              alfa=200),
            T("horas con un motor", (540, 560), tam=88, color=AZUL, cue="horas"),
        ],
    )

    e5 = Escena(
        "Y si fallan los dos, el avión no cae como una piedra: planea. Desde diez kilómetros de altura, puede "
        "recorrer más de cien kilómetros.",
        [
            E([np.array([(140, 700), (140, 1380), (960, 1380)])], color="#868e96", ancho=5, capa=1, cue="planea"),
            E(flecha((200, 720), (900, 1330), cabeza=30), color=AZUL, ancho=10, cue="planea", capa=3),
            *avion(240, 720, 0.25, cue="planea", capa=5),
            T("10 km", (210, 1000), tam=78, color="#495057", cue="diez"),
            T("+100 km", (560, 1460), tam=100, color=AZUL, cue="cien"),
            T("¡planea!", (680, 800), tam=110, color=VERDE, cue="planea"),
        ],
    )

    pajaros = []
    for x, y in [(700, 640), (780, 700), (860, 630), (640, 720)]:
        pajaros += [np.array([(x - 30, y - 12), (x, y + 6), (x + 30, y - 12)])]
    e6 = Escena(
        "En dos mil nueve, un avión perdió los dos motores al chocar con una bandada de pájaros. El piloto planeó, "
        "y aterrizó sobre el río Hudson, en Nueva York. Se salvaron las ciento cincuenta y cinco personas a bordo.",
        [
            S(rect(0, 1150, 1080, 400)[0], ("lineal", (0, 1150), (0, 1550), ["#90e0ef", "#0077b6"]), capa=0,
              cue="Hudson"),
            *avion(540, 1120, 0.85, cue="aterrizó", capa=2),
            E(pajaros, color="#212529", ancho=7, cue="pájaros", capa=6),
            T("2009 · río Hudson", (540, 500), tam=88, color="#495057", cue="nueve"),
            T("155 personas a salvo", (540, 1480), tam=88, color="#ffffff", cue="salvaron"),
            check(540, 820, tam=1.2, cue="salvaron"),
        ],
    )

    e7 = pregunta("¿Sabías que un avión puede planear sin motores? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
