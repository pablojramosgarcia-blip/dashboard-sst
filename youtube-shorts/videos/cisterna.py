"""La cisterna del váter: un mecanismo sin electricidad de hace más de 200 años."""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta, tubo)

REALISTA = True
SLUG = "009-cisterna"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Así funciona la cisterna de tu váter 🚽 (sin electricidad)",
    "Una tapa de goma, un sifón con forma de S y un flotador: así funciona la cisterna, sin un solo cable. "
    "Y el agua que queda en la taza tiene una misión: frenar los malos olores. 🚽\n\n"
    "¿Sabías para qué servía ese agua? Te leo 👇",
    ["cisterna", "váter", "inodoro", "cómo funciona", "fontanería"],
    "Así funciona la cisterna de tu váter 🚽 Todo sin electricidad 🤯 👇",
)
AGUA, PORC = "#4ea8de", "#f8f9fa"


def vater(cx, base, s=1.0, cue=None):
    """Inodoro con volumen visto de tres cuartos."""
    k = s
    els = [sombra(cx, base + 10, 230 * k, 34 * k, cue=cue)]
    it = Iso(cx - 30 * k, base - 470 * k, esc=k)
    els += it.caja(-150, -40, 0, 300, 110, 250, "#f1f3f5", cue=cue, capa=1)
    boton = it.p(0, 15, 250)
    els.append(S(ell(boton[0], boton[1], 34 * k, 18 * k), ("radial", (boton[0] - 8, boton[1] - 6), 40 * k,
                                                          ["#ffffff", "#adb5bd", "#6c757d"]), cue=cue, capa=2))
    pie = np.array([(cx - 85 * k, base), (cx - 70 * k, base - 170 * k), (cx + 70 * k, base - 170 * k),
                    (cx + 85 * k, base)])
    cuerpo = curva([(cx - 200 * k, base - 330 * k), (cx - 185 * k, base - 240 * k), (cx - 90 * k, base - 160 * k),
                    (cx + 90 * k, base - 160 * k), (cx + 185 * k, base - 240 * k), (cx + 200 * k, base - 330 * k)])[0]
    els += [
        S(ell(cx, base, 100 * k, 26 * k), "#dee2e6", cue=cue, capa=2),
        S(pie, ("lineal", (cx - 85 * k, 0), (cx + 85 * k, 0), ["#dee2e6", "#ffffff", "#adb5bd"]), cue=cue, capa=2),
        S(cuerpo, ("lineal", (cx - 200 * k, 0), (cx + 200 * k, 0), ["#dee2e6", "#ffffff", "#ced4da", "#adb5bd"],
                   [0, 0.35, 0.7, 1]), cue=cue, capa=3),
        S(ell(cx, base - 330 * k, 205 * k, 80 * k), ("lineal", (0, base - 410 * k), (0, base - 250 * k),
                                                     ["#ffffff", "#dee2e6"]), cue=cue, capa=4),
        S(ell(cx, base - 325 * k, 150 * k, 52 * k), ("radial", (cx, base - 340 * k), 160 * k,
                                                     ["#a9d6f5", "#5aa9e6", "#2b6cb0"]), cue=cue, capa=5),
        L([pie, cuerpo, ell(cx, base - 330 * k, 205 * k, 80 * k), ell(cx, base - 325 * k, 150 * k, 52 * k)],
          cue=cue, capa=6),
    ]
    return els


def corte(cue=None):
    """Corte lateral: tanque arriba y taza con su sifón abajo."""
    els = []
    tanque = rect(130, 560, 420, 340, r=18)[0]
    interior = rect(155, 585, 370, 300, r=10)[0]
    els += [
        S(tanque, ("lineal", (130, 0), (550, 0), ["#ffffff", "#e9ecef", "#ced4da"]), cue=cue, capa=0),
        S(interior, ("lineal", (0, 585), (0, 885), ["#f8f9fa", "#e9ecef"]), cue=cue, capa=1),
        S(rect(155, 650, 370, 235, r=10)[0], ("lineal", (0, 650), (0, 885), ["#a9d6f5", AGUA]), cue=cue, capa=2,
          alfa=220),
        L([tanque, interior], cue=cue, capa=3),
    ]
    # tubo de rebose y válvula de llenado
    els += cilindro(250, 620, 16, 6, 260, "#ced4da", cue=cue, capa=4)
    els += cilindro(460, 640, 14, 5, 245, "#adb5bd", cue=cue, capa=4)
    # taza en corte con sifón
    taza = curva([(160, 1000), (190, 1120), (300, 1230), (420, 1270), (500, 1260)])[0]
    exterior = curva([(120, 990), (150, 1150), (300, 1300), (480, 1330), (560, 1310)])[0]
    els += [
        S(np.vstack([exterior, taza[::-1]]), ("lineal", (120, 0), (560, 0), ["#ffffff", "#dee2e6"]), cue=cue, capa=1),
        L([taza, exterior, np.array([(120, 990), (720, 990)])], cue=cue, capa=3),
        S(np.vstack([curva([(230, 1150), (300, 1230), (420, 1268), (500, 1258)])[0], [(500, 1180), (230, 1180)]]),
          ("lineal", (0, 1150), (0, 1270), ["#a9d6f5", AGUA]), cue=cue, capa=2, alfa=220),
    ]
    els += tubo([(500, 1255), (600, 1240), (660, 1150), (720, 1180), (740, 1300), (760, 1470)], "#dee2e6",
                ancho=46, cue=cue, capa=2)
    els += tubo([(340, 900), (340, 1000)], "#ced4da", ancho=40, cue=cue, capa=2, suave=False)
    return els


def tapa_goma(anim=None, cue=None):
    return [S(ell(340, 893, 58, 16), ("lineal", (0, 880), (0, 910), ["#ff6b6b", "#9d0208"]), cue=cue, capa=6,
              anim=anim),
            L([ell(340, 893, 58, 16)], cue=cue, capa=7, anim=anim)]


def flotador(y, anim=None, cue=None):
    return [E(linea((460, 660), (385, y)), color="#495057", ancho=8, cue=cue, capa=6, anim=anim),
            *esfera(370, y, 34, "#f77f00", cue=cue, capa=7, anim=anim)]


def escenas():
    e1 = Escena(
        "Este mecanismo de tu baño apenas ha cambiado en más de doscientos años. Y funciona sin un solo cable.",
        vater(540, 1520) + [
            T("+200 años", (540, 480), tam=140, color=ROJO, cue="doscientos"),
            T("sin electricidad", (540, 600), tam=80, color="#495057", cue="cable"),
        ],
    )

    e2 = Escena(
        "Todo empieza en el tanque de arriba: un depósito lleno de agua, que espera tu señal.",
        corte() + tapa_goma() + flotador(700) + [
            T("tanque", (780, 650), tam=90, color=AZUL, cue="tanque"),
            E(flecha((680, 680), (540, 720), cabeza=24), color=AZUL, ancho=7, cue="tanque", capa=20),
        ],
    )

    sube = {"tipo": "giro_a", "cue": "levanta", "ang": -40, "dur": 0.5, "pivot": (282, 893)}
    e3 = Escena(
        "Al pulsar el botón, se levanta una tapa de goma en el fondo, y toda el agua cae de golpe a la taza.",
        corte() + tapa_goma(anim=sube) + flotador(700) + [
            S(ell(330, 560, 40, 14), ("radial", (320, 552), 45, ["#ffffff", "#adb5bd"]), cue="botón", capa=10),
            T("tapa de goma", (800, 900), tam=78, color=ROJO, cue="tapa"),
            E(flecha((640, 900), (420, 890), cabeza=24), color=ROJO, ancho=7, cue="tapa", capa=20),
            E(flecha((340, 920), (340, 1060), cabeza=30) + flecha((300, 1000), (250, 1110), cabeza=26)
              + flecha((380, 1000), (430, 1120), cabeza=26), color=AGUA, ancho=12, cue="cae", capa=20),
            T("¡de golpe!", (800, 1080), tam=90, color=AZUL, cue="golpe"),
        ],
    )

    e4 = Escena(
        "Y aquí viene la magia: esa curva escondida en la taza, el sifón. Cuando se llena de golpe, el agua "
        "tira de todo hacia abajo, como cuando sorbes con una pajita.",
        [
            S(rect(470, 1100, 320, 400, r=120)[0], VERDE, alfa=70, blur=40, capa=-1, cue="curva"),
            T("sifón", (880, 1150), tam=95, color=VERDE, cue="sifón"),
            E(flecha((580, 1250), (650, 1170), cabeza=24) + flecha((700, 1160), (745, 1330), cabeza=24)
              + flecha((750, 1360), (760, 1480), cabeza=24), color="#1d4ed8", ancho=9, cue="tira", capa=20),
            T("¡glu, glu!", (300, 1450), tam=100, color=AZUL, cue="abajo"),
            T("como una pajita", (540, 1580), tam=72, color="#495057", cue="pajita"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("curva", 560, 1200, 1.35), ("pajita", 540, 1080, 1.05)],
        continuar=True,
    )

    baja = {"tipo": "giro_a", "cue": "baja", "ang": 22, "dur": 0.8, "pivot": (460, 660)}
    e5 = Escena(
        "Mientras tanto, en el tanque, un flotador baja con el agua, y abre una válvula para rellenarlo.",
        corte() + tapa_goma() + flotador(700, anim=baja) + [
            T("flotador", (800, 760), tam=85, color="#f77f00", cue="flotador"),
            E(flecha((680, 770), (420, 760), cabeza=24), color="#f77f00", ancho=7, cue="flotador", capa=20),
            E(flecha((460, 620), (460, 700), cabeza=22) + flecha((480, 620), (520, 690), cabeza=22), color=AGUA,
              ancho=9, cue="válvula", capa=20),
            T("¡se rellena!", (780, 600), tam=80, color=AZUL, cue="rellenarlo"),
        ],
    )

    e6 = Escena(
        "Cuando el agua sube, el flotador sube con ella, y cierra el grifo. Todo, sin electricidad.",
        corte() + tapa_goma() + flotador(700) + [
            E(flecha((370, 780), (370, 690), cabeza=24), color="#f77f00", ancho=9, cue="sube", capa=20),
            T("cierra", (780, 700), tam=85, color=VERDE, cue="cierra"),
            check(800, 820, tam=1.1, cue="cierra", delay=0.3),
            T("sin electricidad", (540, 1500), tam=88, color=VERDE, cue="electricidad"),
        ],
    )

    olores = []
    for x in (700, 760, 820):
        olores += curva([(x, 1500), (x - 20, 1430), (x + 20, 1360), (x, 1300)])
    e7 = Escena(
        "¿Y el agua que siempre queda en la taza? Es un tapón de agua, que impide que suban los malos olores "
        "de la tubería.",
        corte() + [
            S(rect(230, 1170, 280, 100, r=40)[0], AZUL, alfa=80, blur=30, capa=-1, cue="queda"),
            T("tapón de agua", (330, 1440), tam=82, color=AZUL, cue="tapón"),
            E(olores, color="#6a994e", ancho=9, cue="olores", capa=20),
            cruz(760, 1240, tam=0.9, cue="impide"),
            T("malos olores", (800, 1600), tam=70, color="#6a994e", cue="olores"),
        ],
    )

    papel = rect(170, 650, 330, 420, r=10)[0]
    e8 = Escena(
        "Esa curva la patentó Alexander Cumming en mil setecientos setenta y cinco. Y la seguimos usando hoy.",
        [
            S(rect(182, 665, 330, 420, r=10)[0], "#000000", alfa=45, blur=14, capa=0),
            S(papel, ("lineal", (0, 650), (0, 1070), ["#fffdf5", "#ead7b8"]), capa=1, cue="patentó"),
            L([papel] + [np.array([(205, y), (465, y)]) for y in range(720, 960, 40)], capa=2, cue="patentó"),
            E(curva([(250, 990), (300, 1040), (360, 980), (420, 1040)]), color="#1d3557", ancho=8, cue="patentó",
              capa=3),
            T("1775", (780, 720), tam=150, color=ROJO, cue="setenta"),
            T("Alexander", (780, 880), tam=70, cue="Cumming"),
            T("Cumming", (780, 960), tam=70, cue="Cumming"),
            *tubo([(620, 1180), (720, 1180), (780, 1100), (850, 1140), (870, 1280), (880, 1420)], "#dee2e6",
                  ancho=50, cue="usando"),
        ],
    )

    e9 = pregunta("¿Sabías para qué servía el agua que queda en la taza? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, cta()]
