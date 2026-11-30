"""El freno ABS: frena y suelta hasta 15 veces por segundo."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, flecha_curva, linea, rect
from volumen import Iso, L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, coche, cruz, cta, ell, metadatos, pregunta)

SLUG = "007-freno-abs"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Tu coche frena y suelta 15 veces por segundo 🚗💥",
    "Sin ABS, si frenas fuerte las ruedas se bloquean, el coche patina y aunque gires el volante sigue recto. "
    "El ABS suelta y aprieta el freno muchas veces por segundo para que puedas esquivar. Si el pedal vibra: "
    "¡no lo sueltes! 🦶\n\n¿Has notado alguna vez el pedal vibrar? Te leo 👇",
    ["ABS", "frenos", "seguridad vial", "coches", "cómo funciona", "conducción"],
    "Tu coche frena y suelta 15 veces por segundo 🚗💥 Si el pedal vibra… ¡no lo sueltes! 👇",
)
NARANJA_C = "#f77f00"


def carretera(ir, largo=1150, ancho=260, cue=None):
    P = ir.p
    asfalto = ir.pts([(0, 0, 0), (largo, 0, 0), (largo, ancho, 0), (0, ancho, 0)])
    els = [
        S(asfalto, ("lineal", tuple(asfalto[0]), tuple(asfalto[2]), ["#6c757d", "#495057"]), cue=cue, capa=-3),
        E([np.array([P(0, 0, 0), P(largo, 0, 0)]), np.array([P(0, ancho, 0), P(largo, ancho, 0)])],
          color="#ffffff", ancho=7, cue=cue, capa=-2, vel=3600, temb=0.5),
    ]
    rayas = []
    for x in range(30, largo, 120):
        rayas.append(np.array([P(x, ancho / 2, 0), P(x + 60, ancho / 2, 0)]))
    els.append(E(rayas, color="#ffffff", ancho=8, cue=cue, capa=-2, vel=4000, temb=0.3))
    return els


def cono(x, y, s=1.0, cue=None, capa=5):
    cuerpo = np.array([(x - 45 * s, y), (x - 12 * s, y - 150 * s), (x + 12 * s, y - 150 * s), (x + 45 * s, y)])
    banda = np.array([(x - 32 * s, y - 60 * s), (x - 22 * s, y - 100 * s), (x + 22 * s, y - 100 * s),
                      (x + 32 * s, y - 60 * s)])
    base = np.array([(x - 65 * s, y), (x, y - 25 * s), (x + 65 * s, y), (x, y + 25 * s)])
    return [
        S(ell(x + 10, y + 12, 70 * s, 18 * s), "#000000", alfa=60, blur=8, cue=cue, capa=capa - 1),
        S(base, "#e85d04", cue=cue, capa=capa),
        S(cuerpo, ("lineal", (x - 45 * s, 0), (x + 45 * s, 0), ["#ffb703", NARANJA_C, "#c75000"]), cue=cue,
          capa=capa + 1),
        S(banda, "#ffffff", cue=cue, capa=capa + 2),
        L([cuerpo, base], cue=cue, capa=capa + 2, ancho=5),
    ]


def candado(x, y, s=1.0, cue=None, capa=10):
    cuerpo = rect(x - 45 * s, y - 20 * s, 90 * s, 75 * s, r=10 * s)[0]
    return [
        E(arco(x, y - 20 * s, 32 * s, 180, 360), color="#868e96", ancho=13 * s, cue=cue, capa=capa),
        S(cuerpo, ("lineal", (0, y - 20 * s), (0, y + 55 * s), ["#ffe066", "#d4a017"]), cue=cue, capa=capa + 1),
        L([cuerpo], cue=cue, capa=capa + 2, ancho=5),
        S(ell(x, y + 12 * s, 9 * s, 12 * s), "#212529", cue=cue, capa=capa + 3),
    ]


def volante(cx, cy, r, cue=None, anim=None, capa=2):
    aro_ext, aro_int = ell(cx, cy, r, r), ell(cx, cy, r * 0.8, r * 0.8)[::-1]
    return [
        S(ell(cx + 12, cy + 18, r, r), "#000000", alfa=50, blur=14, cue=cue, capa=capa - 1, anim=anim),
        S([aro_ext, aro_int], ("radial", (cx - r * 0.4, cy - r * 0.4), r * 1.6, ["#6c757d", "#343a40", "#111111"]),
          cue=cue, capa=capa, anim=anim),
        S([np.array([(cx - r * 0.82, cy - 18), (cx + r * 0.82, cy - 18), (cx + r * 0.82, cy + 18),
                     (cx - r * 0.82, cy + 18)]),
           np.array([(cx - 18, cy), (cx + 18, cy), (cx + 18, cy + r * 0.82), (cx - 18, cy + r * 0.82)])],
          "#343a40", cue=cue, capa=capa, anim=anim),
        *esfera(cx, cy, r * 0.3, "#495057", cue=cue, capa=capa + 1, anim=anim),
        L([aro_ext, ell(cx, cy, r * 0.8, r * 0.8)], cue=cue, capa=capa + 2, anim=anim),
    ]


def rueda(cx, cy, r, cue=None, anim=None, capa=1, dientes=True):
    els = [
        S(ell(cx, cy, r, r), ("radial", (cx - r * 0.3, cy - r * 0.3), r * 1.3, ["#495057", "#212529", "#000000"]),
          cue=cue, capa=capa),
        S(ell(cx, cy, r * 0.64, r * 0.64), ("radial", (cx - r * 0.2, cy - r * 0.2), r, ["#ffffff", "#adb5bd",
                                                                                         "#6c757d"]),
          cue=cue, capa=capa + 1, anim=anim),
    ]
    rayos = []
    for k in range(5):
        a = math.radians(k * 72 - 90)
        rayos += linea((cx + r * 0.2 * math.cos(a), cy + r * 0.2 * math.sin(a)),
                       (cx + r * 0.6 * math.cos(a), cy + r * 0.6 * math.sin(a)))
    els.append(E(rayos, color="#495057", ancho=r * 0.08, cue=cue, capa=capa + 2, anim=anim, temb=0.4))
    if dientes:
        pts = []
        for k in range(48):
            a = math.radians(k * 7.5)
            rr = r * (0.5 if k % 2 == 0 else 0.44)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        pts.append(pts[0])
        els.append(S([np.array(pts), ell(cx, cy, r * 0.36, r * 0.36)[::-1]], "#d08c60", cue=cue, capa=capa + 3,
                     anim=anim))
    els += esfera(cx, cy, r * 0.16, "#868e96", cue=cue, capa=capa + 4, anim=anim)
    els.append(L([ell(cx, cy, r, r), ell(cx, cy, r * 0.64, r * 0.64)], cue=cue, capa=capa + 4))
    return els


def escenas():
    ir = Iso(-100, 700)
    P = ir.p
    centro_coche = P(600, 130, 60)

    # 1 · gancho
    e1 = Escena(
        "Cuando frenas de golpe, tu coche frena y suelta hasta quince veces por segundo. "
        "Y eso te puede salvar la vida.",
        [
            *coche(540, 1000, ROJO, esc=1.4),
            E(arco(380, 1150, 110, 120, 200) + arco(380, 1150, 150, 120, 200) + arco(700, 1240, 110, 340, 60)
              + arco(700, 1240, 150, 340, 60), color=NARANJA_C, ancho=7, cue="suelta"),
            T("¡15 veces", (540, 560), tam=130, color=ROJO, cue="quince"),
            T("por segundo!", (540, 680), tam=110, color=ROJO, cue="segundo"),
            check(540, 1460, tam=1.3, cue="salvar"),
        ],
    )

    # 2 · sin ABS: ruedas bloqueadas, patina
    huellas = [np.array([P(120, y, 0), P(470, y, 0)]) for y in (75, 190)]
    e2 = Escena(
        "Sin ABS, si frenas fuerte, las ruedas se bloquean: dejan de girar, y el coche patina como sobre hielo.",
        carretera(ir) + [
            *coche(centro_coche[0], centro_coche[1], ROJO, esc=1.0),
            E(huellas, color="#111111", ancho=16, cue="patina", alfa=200, temb=0.8, capa=-1),
            *candado(centro_coche[0] + 10, centro_coche[1] - 210, cue="bloquean"),
            T("¡BLOQUEADAS!", (560, 520), tam=110, color=ROJO, cue="bloquean"),
            T("sin ABS", (780, 1420), tam=95, color="#495057", cue="ABS"),
            T("como sobre hielo", (330, 1500), tam=75, color=AZUL, cue="hielo"),
        ],
    )

    # 3 · aunque gires, sigue recto
    gira = {"tipo": "rotar", "cue": "gires", "amp": 45, "freq": 0.8, "pivot": (790, 640)}
    cono_p = P(1000, 130, 0)
    e3 = Escena(
        "Y lo peor: con las ruedas bloqueadas, aunque gires el volante, el coche sigue recto.",
        carretera(ir) + [
            *coche(centro_coche[0], centro_coche[1], ROJO, esc=1.0),
            *cono(cono_p[0], cono_p[1], 0.9),
            *volante(790, 640, 140, cue="volante", anim=gira),
            E(flecha(P(770, 130, 20), P(960, 130, 20), cabeza=30), color=ROJO, ancho=10, cue="recto", capa=8),
            T("¡sigue recto!", (300, 560), tam=95, color=ROJO, cue="recto"),
            cruz(cono_p[0] - 10, cono_p[1] - 80, tam=0.8, cue="recto", delay=0.6),
        ],
    )

    # 4 · sensor en cada rueda
    giro = {"tipo": "girar", "cue": "rueda", "vel": 160, "pivot": (480, 1000)}
    sensor = rect(640, 720, 80, 60, r=10)[0]
    e4 = Escena(
        "El ABS tiene un sensor en cada rueda, que vigila lo rápido que gira.",
        [
            sombra(500, 1300, 280, 34),
            *rueda(480, 1000, 280, anim=giro),
            S(sensor, ("lineal", (0, 720), (0, 780), ["#495057", "#212529"]), cue="sensor", capa=20),
            L([sensor], cue="sensor", capa=21),
            E(curva([(720, 740), (820, 700), (860, 600), (960, 560)]), color="#212529", ancho=9, cue="sensor",
              capa=20),
            E(arco(680, 750, 50, 200, 250) + arco(680, 750, 80, 200, 250), color=VERDE, ancho=6, cue="vigila",
              capa=22),
            T("sensor", (870, 820), tam=95, color=VERDE, cue="sensor"),
            T("¿cuánto gira?", (540, 1450), tam=90, color=AZUL, cue="rápido"),
        ],
    )

    # 5 · suelta y aprieta
    agarra = {"tipo": "vibrar", "cue": "suelta", "amp": 6, "freq": 9}
    agujeros = []
    for k in range(8):
        a = math.radians(k * 45)
        agujeros.append(ell(480 + 150 * math.cos(a), 820 + 150 * math.sin(a), 14, 14))
    pinza = rect(560, 560, 200, 150, r=30)[0]
    onda = [(150, 1420)]
    x = 150
    for i in range(9):
        y_alto, y_bajo = 1320, 1420
        onda += [(x, y_alto), (x + 45, y_alto), (x + 45, y_bajo), (x + 85, y_bajo)]
        x += 85
    e5 = Escena(
        "Cuando detecta que una rueda va a bloquearse, suelta el freno un instante, y lo vuelve a apretar, "
        "muchas veces por segundo.",
        [
            sombra(500, 1120, 250, 30),
            S([ell(480, 820, 260, 260)] + [a[::-1] for a in agujeros],
              ("radial", (420, 760), 330, ["#f8f9fa", "#adb5bd", "#6c757d"]), capa=1),
            L([ell(480, 820, 260, 260), ell(480, 820, 90, 90)] + agujeros, capa=2, vel=3200),
            *esfera(480, 820, 70, "#868e96", capa=3),
            S(pinza, ("lineal", (560, 0), (760, 0), ["#ff6b6b", ROJO, "#9d0208"]), capa=5, anim=agarra),
            L([pinza], capa=6, anim=agarra),
            T("ABS", (660, 645), tam=70, color="#ffffff", cue="detecta", fuente="Nunito-ExtraBold.ttf"),
            E([np.array(onda)], color=ROJO, ancho=7, cue="suelta", vel=900, capa=8),
            T("aprieta", (240, 1280), tam=60, color=ROJO, cue="apretar"),
            T("suelta", (330, 1480), tam=60, color=AZUL, cue="suelta"),
            T("¡muchas veces por segundo!", (540, 1580), tam=72, color="#495057", cue="muchas"),
        ],
    )

    # 6 · puedes esquivar
    camino = [P(770, 130, 15), P(870, 60, 15), P(990, 20, 15), P(1100, 60, 15)]
    e6 = Escena(
        "Así, la rueda sigue girando, frena casi lo mismo, y lo más importante: puedes esquivar el obstáculo.",
        carretera(ir) + [
            *coche(centro_coche[0], centro_coche[1], AZUL, esc=1.0),
            *cono(cono_p[0], cono_p[1], 0.9),
            E(flecha_curva(camino, cabeza=30), color=VERDE, ancho=10, cue="esquivar", capa=8),
            T("con ABS", (780, 1420), tam=95, color=VERDE, cue="Así"),
            T("¡puedes esquivar!", (420, 560), tam=95, color=VERDE, cue="esquivar"),
            check(820, 600, tam=1.0, cue="obstáculo"),
        ],
    )

    # 7 · si el pedal vibra, no lo sueltes
    vib = {"tipo": "vibrar", "cue": "vibra", "amp": 7, "freq": 11}
    pedal = rect(360, 930, 300, 190, r=40)[0]
    surcos = [np.array([(400, y), (620, y)]) for y in (975, 1025, 1075)]
    zapato = curva([(305, 950), (300, 860), (310, 790), (390, 780), (440, 820), (560, 850), (680, 885),
                    (725, 925), (715, 950), (305, 950)])[0]
    suela = rect(295, 940, 440, 26, r=12)[0]
    cordones = [np.array([(470 + 30 * k, 830 + 9 * k), (490 + 30 * k, 868 + 9 * k)]) for k in range(4)]
    e7 = Escena(
        "Por eso, si notas que el pedal vibra al frenar, no lo sueltes: es el ABS trabajando. "
        "Mantén el pie firme, y gira.",
        [
            E(linea((510, 560), (510, 935)), color="#495057", ancho=34, temb=0.4, capa=0),
            S(ell(530, 1150, 200, 30), "#000000", alfa=50, blur=14, capa=-1),
            S(pedal, ("lineal", (0, 930), (0, 1120), ["#495057", "#212529"]), capa=1, anim=vib),
            E(surcos, color="#6c757d", ancho=8, capa=2, anim=vib, temb=0.4),
            L([pedal], capa=2, anim=vib),
            E(linea((300, 960), (250, 1000)) + linea((300, 1030), (240, 1040)) + linea((720, 960), (770, 1000))
              + linea((720, 1030), (780, 1040)), color=NARANJA_C, ancho=7, cue="vibra", capa=3),
            S(zapato, ("lineal", (0, 780), (0, 950), ["#4361ee", "#1d3557"]), cue="pie", capa=4),
            S(suela, "#212529", cue="pie", capa=5),
            L([zapato, suela], cue="pie", capa=6),
            E(cordones, color="#ffffff", ancho=6, cue="pie", capa=7, temb=0.5),
            T("¡NO LO SUELTES!", (540, 1330), tam=115, color=ROJO, cue="sueltes"),
            T("pie firme… ¡y gira!", (540, 1460), tam=85, color=VERDE, cue="firme"),
        ],
    )

    # 8 · primero en aviones, 1978 en coches
    fuselaje = rect(130, 600, 560, 110, r=55)[0]
    ala = np.array([(330, 670), (520, 670), (420, 820), (300, 820)])
    cola = np.array([(140, 640), (190, 640), (150, 520), (110, 520)])
    ventanas = [ell(x, 640, 12, 14) for x in range(260, 620, 45)]
    e8 = Escena(
        "Curiosamente, el ABS se inventó primero para los aviones. A los coches llegó en mil novecientos setenta y ocho.",
        [
            S(ala, ("lineal", (300, 670), (520, 820), ["#adb5bd", "#6c757d"]), cue="aviones", capa=1),
            S(cola, ("lineal", (110, 520), (190, 640), ["#e63946", "#9d0208"]), cue="aviones", capa=2),
            S(fuselaje, ("lineal", (0, 600), (0, 710), ["#ffffff", "#dee2e6", "#adb5bd"]), cue="aviones", capa=3),
            S(ventanas, "#4ea8de", cue="aviones", capa=4),
            L([fuselaje, ala, cola] + ventanas, cue="aviones", capa=5, vel=3600),
            T("¡primero!", (820, 640), tam=80, color="#495057", cue="primero"),
            E(flecha_curva([(700, 760), (820, 880), (800, 1000)], cabeza=30), color=ROJO, ancho=8, cue="coches",
              capa=6),
            *coche(560, 1250, ROJO, esc=1.1, cue="coches"),
            T("1978", (850, 1100), tam=140, color=ROJO, cue="setenta"),
        ],
    )

    e9 = pregunta("¿Has notado alguna vez el pedal vibrar al frenar fuerte? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, cta()]
