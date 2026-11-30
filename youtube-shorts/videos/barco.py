"""¿Por qué flota un barco de acero de miles de toneladas?"""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "019-barco-flota"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Un clavo se hunde… ¿y un barco de acero FLOTA? 🚢",
    "El agua empuja hacia arriba con una fuerza igual al peso del agua que apartas. Un barco es un cuenco "
    "gigante lleno de aire: aparta tanta agua que flota. Lo descubrió Arquímedes… ¡Eureka! 🛁\n\n"
    "¿Lo sabías? Te leo 👇",
    ["barcos", "Arquímedes", "flotación", "física", "curiosidades"],
    "Un clavo se hunde… ¿y un barco de acero FLOTA? 🚢 👇",
)
AGUA1, AGUA2 = "#90e0ef", "#0077b6"


def agua(y, x0=0, x1=1080, y1=1700, cue=None, capa=0, alfa=210):
    return [
        S(rect(x0, y, x1 - x0, y1 - y)[0], ("lineal", (0, y), (0, y1), [AGUA1, AGUA2]), cue=cue, capa=capa, alfa=alfa),
        E([np.c_[np.linspace(x0, x1, 120), y + 6 * np.sin(np.linspace(0, 18, 120))]], color="#ffffff", ancho=5,
          cue=cue, capa=capa + 1, alfa=200, temb=0),
    ]


def barco(cx, linea_agua, s=1.0, cue=None, capa=2, calado=110):
    k = s
    y_cub = linea_agua - (230 - calado) * k
    casco = np.array([(cx - 400 * k, y_cub), (cx + 440 * k, y_cub), (cx + 380 * k, y_cub + 230 * k),
                      (cx - 360 * k, y_cub + 230 * k)])
    obra_viva = np.array([(cx - 400 * k + 12, linea_agua), (cx + 440 * k - 14, linea_agua),
                          (cx + 380 * k, y_cub + 230 * k), (cx - 360 * k, y_cub + 230 * k)])
    puente = rect(cx - 360 * k, y_cub - 170 * k, 130 * k, 170 * k, r=8)[0]
    conts = []
    colores = ["#e63946", "#f4a261", "#2a9d8f", "#457b9d", "#e9c46a"]
    for i in range(5):
        for j in range(2):
            conts.append((rect(cx + (-200 + i * 110) * k, y_cub - (60 + j * 60) * k, 104 * k, 56 * k, r=4)[0],
                          colores[(i + j) % 5]))
    els = [
        S(casco, ("lineal", (0, y_cub), (0, y_cub + 230 * k), ["#343a40", "#111111"]), cue=cue, capa=capa),
        S(obra_viva, ("lineal", (0, linea_agua), (0, y_cub + 230 * k), ["#c1121f", "#780000"]), cue=cue, capa=capa),
        S(puente, ("lineal", (cx - 360 * k, 0), (cx - 230 * k, 0), ["#ffffff", "#ced4da"]), cue=cue, capa=capa + 1),
        S([rect(cx - 345 * k, y_cub - 150 * k, 100 * k, 30 * k, r=4)[0]], "#264653", cue=cue, capa=capa + 2),
        L([casco, puente], cue=cue, capa=capa + 3),
    ]
    for poly, col in conts:
        els.append(S(poly, ("lineal", (0, poly[0][1]), (0, poly[2][1]), [luz(col, 0.2), luz(col, -0.2)]), cue=cue,
                     capa=capa + 1))
    return els, casco


def clavo(cx, top, s=1.0, cue=None, capa=5, anim=None):
    cuerpo = np.array([(cx - 9 * s, top + 20 * s), (cx + 9 * s, top + 20 * s), (cx + 9 * s, top + 230 * s),
                       (cx, top + 270 * s), (cx - 9 * s, top + 230 * s)])
    cabeza = rect(cx - 30 * s, top, 60 * s, 22 * s, r=6)[0]
    return [
        S(cuerpo, ("lineal", (cx - 9 * s, 0), (cx + 9 * s, 0), ["#dee2e6", "#6c757d"]), cue=cue, capa=capa, anim=anim),
        S(cabeza, ("lineal", (0, top), (0, top + 22 * s), ["#f8f9fa", "#868e96"]), cue=cue, capa=capa, anim=anim),
        L([cuerpo, cabeza], cue=cue, capa=capa + 1, anim=anim),
    ]


def escenas():
    hunde = {"tipo": "mover", "cue": "hunde", "dy": 330, "dur": 1.6}
    b1, _ = barco(700, 1150, 0.55, cue="barco")
    e1 = Escena(
        "Un clavo de acero se hunde. Pero un barco de acero, de miles de toneladas, flota. ¿Por qué?",
        agua(1150, cue="clavo", capa=20, alfa=150) + clavo(250, 900, 1.0, cue="clavo", anim=hunde) + b1 + [
            T("se hunde", (250, 760), tam=80, color=ROJO, cue="hunde"),
            T("flota", (700, 760), tam=80, color=VERDE, cue="flota"),
            T("¿por qué?", (540, 520), tam=120, color=AZUL, cue="qué"),
        ],
    )

    bloque = rect(390, 950, 300, 300, r=10)[0]
    e2 = Escena(
        "El agua empuja hacia arriba a todo lo que metes en ella. Y empuja con una fuerza igual al peso del agua "
        "que apartas.",
        agua(1100, cue="agua") + [
            S(bloque, ("lineal", (390, 0), (690, 0), ["#ddb892", "#9c6644"]), cue="metes", capa=3),
            L([bloque], cue="metes", capa=4),
            E(flecha((450, 1420), (450, 1270), cabeza=28) + flecha((540, 1440), (540, 1270), cabeza=28)
              + flecha((630, 1420), (630, 1270), cabeza=28), color=VERDE, ancho=10, cue="arriba", capa=6),
            S(rect(780, 760, 150, 150, r=8)[0], ("lineal", (0, 760), (0, 910), [AGUA1, AGUA2]), cue="apartas",
              capa=5),
            E(flecha((700, 1060), (790, 930), cabeza=24), color=AZUL, ancho=6, cue="apartas", capa=6),
            T("agua apartada", (850, 700), tam=62, color=AZUL, cue="apartas"),
            T("empuje = peso del agua apartada", (540, 520), tam=66, color=VERDE, cue="fuerza"),
        ],
    )

    e3 = Escena(
        "Un clavo es macizo: aparta muy poquita agua, pesa más que ella, y se hunde.",
        agua(950, cue="clavo") + clavo(540, 1100, 1.4, cue="clavo") + [
            S(rect(500, 760, 28, 28, r=3)[0], AGUA2, cue="poquita", capa=6),
            T("poquita agua", (540, 700), tam=70, color=AZUL, cue="poquita"),
            E(flecha((540, 1530), (540, 1620), cabeza=26), color=ROJO, ancho=9, cue="hunde", capa=8),
            T("¡se hunde!", (540, 520), tam=110, color=ROJO, cue="hunde"),
        ],
    )

    b4, casco4 = barco(540, 1060, 1.0, cue="barco")
    e4 = Escena(
        "Pero un barco es como un cuenco gigante, lleno de aire. Al hundirse solo un poco, aparta muchísima agua.",
        agua(1060, cue="barco", capa=20, alfa=150) + b4 + [
            S(rect(160, 1060, 800, 125, r=10)[0], "#ffd60a", alfa=110, blur=10, cue="aparta", capa=22),
            T("aire dentro", (540, 620), tam=90, color="#495057", cue="aire"),
            T("¡muchísima agua!", (540, 1450), tam=100, color="#ffffff", cue="muchísima"),
        ],
    )

    e5 = Escena(
        "Cuando el agua apartada pesa lo mismo que el barco, deja de hundirse. Y flota.",
        [
            E([np.array([(540, 1300), (540, 860)])], color="#495057", ancho=14, capa=1, cue="agua"),
            S(np.array([(460, 1320), (620, 1320), (540, 1260)]), "#495057", capa=1, cue="agua"),
            E([np.array([(220, 860), (860, 860)])], color="#495057", ancho=12, capa=2, cue="agua"),
            *barco(260, 820, 0.28, cue="barco", capa=4)[0],
            S(rect(720, 700, 170, 150, r=8)[0], ("lineal", (0, 700), (0, 850), [AGUA1, AGUA2]), cue="agua", capa=4),
            T("=", (540, 760), tam=120, color=VERDE, cue="mismo"),
            check(540, 1440, tam=1.3, cue="flota"),
            T("¡flota!", (540, 560), tam=130, color=VERDE, cue="flota"),
        ],
    )

    b6, casco6 = barco(540, 1060, 1.0, cue="marca")
    marca = [ell(300, 1060, 55, 55), np.array([(230, 1060), (370, 1060)])]
    e6 = Escena(
        "Por eso los barcos llevan una marca pintada en el casco: si se hunde por encima de esa línea, va "
        "demasiado cargado.",
        agua(1060, cue="marca", capa=20, alfa=150) + b6 + [
            E(marca, color="#ffffff", ancho=7, cue="marca", capa=12),
            S(ell(300, 1060, 80, 80), "#ffd60a", alfa=90, blur=20, cue="marca", capa=11),
            T("línea de carga", (540, 620), tam=90, color="#495057", cue="línea"),
            cruz(780, 1420, tam=0.7, cue="cargado"),
            T("¡demasiado cargado!", (540, 1520), tam=78, color="#ffd60a", cue="cargado"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("marca", 360, 1060, 1.6), ("cargado", 540, 1080, 1.0)],
    )

    banera = curva([(200, 1050), (230, 1250), (540, 1300), (850, 1250), (880, 1050)])[0]
    e7 = Escena(
        "Esto lo descubrió Arquímedes, hace más de dos mil años. Cuenta la leyenda que se le ocurrió en la bañera, "
        "y salió gritando: ¡Eureka!",
        [
            S(np.vstack([banera, [(880, 1050), (200, 1050)]]), ("lineal", (0, 1050), (0, 1300),
                                                                 ["#ffffff", "#ced4da"]), capa=1, cue="bañera"),
            S(ell(540, 1050, 340, 40), ("lineal", (0, 1010), (0, 1090), [AGUA1, AGUA2]), capa=2, cue="bañera"),
            L([banera, ell(540, 1050, 340, 40)], capa=3, cue="bañera"),
            *esfera(540, 980, 70, "#f1c27d", capa=4, cue="bañera"),
            E([np.array([(260, 1300), (240, 1360)]), np.array([(820, 1300), (840, 1360)])], color="#adb5bd",
              ancho=12, capa=0, cue="bañera"),
            T("Arquímedes", (540, 560), tam=95, cue="Arquímedes"),
            T("+2.000 años", (540, 680), tam=88, color="#495057", cue="dos"),
            T("¡EUREKA!", (540, 1480), tam=150, color=ROJO, cue="Eureka"),
        ],
    )

    e8 = pregunta("¿Sabías por qué flota un barco de acero? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
