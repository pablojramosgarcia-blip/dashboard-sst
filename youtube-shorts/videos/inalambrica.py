"""Carga inalámbrica: electricidad que salta por el aire."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, calor, check, cruz, cta, ell, metadatos, pregunta)
from videos.tactil import movil

REALISTA = True
SLUG = "015-carga-inalambrica"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Así carga tu móvil SIN cable ⚡📱",
    "Dos bobinas de cobre y un campo magnético que cambia sin parar: es la inducción que descubrió Faraday en "
    "1831. Por eso el móvil tiene que estar bien centrado… y se calienta un poco. 🔌\n\n"
    "¿Cable o sin cable? Te leo 👇",
    ["carga inalámbrica", "móvil", "inducción", "Faraday", "cómo funciona"],
    "Así carga tu móvil SIN cable ⚡📱 Electricidad que salta por el aire 👇",
)
COBRE, CAMPO = "#d08c60", "#7b2cbf"


def bobina(cx, cy, rx=150, ry=60, vueltas=7, cue=None, capa=0, color=COBRE, delay=0.0):
    t = np.linspace(0, vueltas * 2 * math.pi, vueltas * 60)
    r = np.linspace(0.18, 1.0, len(t))
    pts = np.c_[cx + rx * r * np.cos(t), cy + ry * r * np.sin(t)]
    return [
        E([pts], color=luz(color, -0.4), ancho=13, cue=cue, capa=capa, temb=0, delay=delay),
        E([pts], color=color, ancho=9, cue=cue, capa=capa, temb=0, delay=delay, sonido=False),
        E([pts + np.array([-2, -3])], color=luz(color, 0.5), ancho=3, cue=cue, capa=capa, temb=0, delay=delay,
          sonido=False),
    ]


def base(cx, cy, cue=None, abierta=False, luz_on=False):
    els = [sombra(cx + 10, cy + 70, 280, 50, cue=cue)]
    els += disco(cx, cy, 260, 100, 40, "#343a40", cue=cue, capa=0)
    if not abierta:
        els.append(S(ell(cx, cy, 230, 86), ("radial", (cx - 60, cy - 30), 260, ["#6c757d", "#212529"]), cue=cue,
                     capa=1))
    else:
        els.append(S(ell(cx, cy, 235, 88), "#1b1b1f", cue=cue, capa=1))
        els += bobina(cx, cy, 190, 70, cue=cue, capa=2)
    if luz_on:
        els.append(S(ell(cx, cy + 20, 300, 40), "#4cc9f0", alfa=90, blur=24, cue=cue, capa=-1))
    return els


def campo(cx, cy, alto=420, cue=None, capa=8, delay=0.0):
    a = {"tipo": "vibrar", "cue": cue or 0.0, "amp": 5, "freq": 3}
    tr = []
    for k, w in enumerate((90, 170, 250)):
        tr += curva([(cx, cy), (cx - w * 0.3, cy - alto * (0.4 + 0.15 * k)), (cx - w, cy - alto * 0.3),
                     (cx - w * 1.1, cy), (cx - w * 0.7, cy + 50)])
        tr += curva([(cx, cy), (cx + w * 0.3, cy - alto * (0.4 + 0.15 * k)), (cx + w, cy - alto * 0.3),
                     (cx + w * 1.1, cy), (cx + w * 0.7, cy + 50)])
    return [E(tr, color=CAMPO, ancho=6, cue=cue, capa=capa, alfa=190, delay=delay, anim=a)]


def escenas():
    m1, _, _ = movil(540, 1085, 1.0)
    e1 = Escena(
        "Electricidad que salta por el aire: así carga tu móvil, sin ningún cable.",
        base(540, 1150, luz_on=True) + m1 + [
            T("¡sin cable!", (540, 520), tam=130, color=AZUL, cue="cable"),
            S(ell(540, 1150, 160, 60), "#4cc9f0", alfa=120, blur=30, cue="aire", capa=5),
        ],
    )

    e2 = Escena(
        "Dentro de la base hay una bobina: un hilo de cobre, enrollado muchas veces.",
        base(540, 1100, abierta=True) + [
            T("bobina de cobre", (540, 600), tam=100, color="#b5651d", cue="bobina"),
            T("enrollado muchas veces", (540, 1420), tam=78, color="#495057", cue="enrollado"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("bobina", 540, 1080, 1.3)],
    )

    e3 = Escena(
        "Al enchufarla, la corriente va y viene muy rápido, y crea un campo magnético que cambia sin parar.",
        base(540, 1150, abierta=True) + campo(540, 1130, cue="campo") + [
            E(flecha((240, 1350), (400, 1350), cabeza=26) + flecha((840, 1420), (680, 1420), cabeza=26), color=ROJO,
              ancho=8, cue="corriente", capa=10),
            T("va y viene", (540, 1520), tam=82, color=ROJO, cue="viene"),
            T("campo magnético", (540, 560), tam=95, color=CAMPO, cue="magnético"),
        ],
    )

    e4 = Escena(
        "En tu móvil hay otra bobina igual. Ese campo que cambia mueve los electrones de su cobre, y aparece "
        "corriente: es la inducción.",
        base(540, 1300, abierta=True) + campo(540, 1280, alto=380, cue="campo") + [
            S(ell(540, 800, 240, 90), "#212529", alfa=230, cue="móvil", capa=3),
            *bobina(540, 800, 170, 62, cue="móvil", capa=4),
            T("móvil", (870, 780), tam=78, color="#495057", cue="móvil"),
            E(flecha((330, 680), (480, 680), cabeza=24) + flecha((750, 700), (600, 700), cabeza=24), color=VERDE,
              ancho=8, cue="corriente", capa=10),
            T("¡inducción!", (540, 520), tam=120, color=VERDE, cue="inducción"),
        ],
    )

    m5, _, _ = movil(700, 1010, 1.0)
    e5 = Escena(
        "Por eso tiene que estar muy cerca y bien centrado. Si lo mueves un poco, deja de cargar.",
        base(500, 1180) + m5 + [
            cruz(540, 600, tam=1.0, cue="mueves"),
            T("¡bien centrado!", (540, 1480), tam=95, color=ROJO, cue="centrado"),
        ],
    )

    m6, _, _ = movil(540, 1085, 1.0)
    e6 = Escena(
        "Y por eso se calienta un poco: parte de la energía se pierde en forma de calor.",
        base(540, 1150, luz_on=True) + m6 + calor(540, 780, n=4, sep=55, cue="calienta", alto=150) + [
            T("se pierde en calor", (540, 520), tam=90, color=ROJO, cue="calor"),
        ],
    )

    cepillo = rect(780, 640, 70, 520, r=35)[0]
    e7 = Escena(
        "La inducción la descubrió Michael Faraday en mil ochocientos treinta y uno. Y tu cepillo de dientes "
        "eléctrico también la usa.",
        [
            T("1831", (540, 560), tam=150, color=ROJO, cue="treinta"),
            T("Michael Faraday", (540, 700), tam=82, cue="Faraday"),
            *bobina(330, 1100, 150, 56, cue="inducción"),
            sombra(820, 1190, 110, 20, cue="cepillo"),
            *cilindro(815, 1120, 95, 32, 60, "#f8f9fa", cue="cepillo", capa=1),
            S(cepillo, ("lineal", (780, 0), (850, 0), ["#ffffff", "#bde0fe", "#4ea8de"]), cue="cepillo", capa=3),
            S(rect(797, 540, 36, 120, r=16)[0], "#e9ecef", cue="cepillo", capa=4),
            S(rect(790, 480, 50, 80, r=12)[0], "#4ea8de", cue="cepillo", capa=5),
            L([cepillo], cue="cepillo", capa=6),
            T("¡tu cepillo también!", (540, 1420), tam=88, color=AZUL, cue="eléctrico"),
        ],
    )

    e8 = pregunta("¿Tú cargas el móvil con cable, o sin cable? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
