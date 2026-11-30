"""¿Cómo funciona una vacuna? (y por qué se llama así)"""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cta, ell, metadatos, pregunta, reloj)
from videos.gps import tierra

REALISTA = True
SLUG = "023-vacuna"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Sabías que VACUNA viene de VACA? 🐄💉",
    "Una vacuna enseña a tus defensas cómo es un microbio sin ponerte enfermo: fabrican anticuerpos y guardan "
    "memoria. La primera la creó Edward Jenner en 1796 usando la viruela de las vacas. 🐄\n\n"
    "¿Lo sabías? Te leo 👇",
    ["vacunas", "sistema inmune", "salud", "historia de la medicina", "curiosidades"],
    "¿Sabías que VACUNA viene de VACA? 🐄💉 Así funciona 👇",
)
VIRUS, GLOBULO, ANTI = "#e63946", "#cdb4db", "#3a86ff"


def virus(cx, cy, r=60, cue=None, capa=0, anim=None, color=VIRUS):
    puas, puntas = [], []
    for k in range(12):
        a = math.radians(k * 30)
        puas += linea((cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * 1.4 * math.cos(a), cy + r * 1.4 * math.sin(a)))
        puntas.append((cx + r * 1.45 * math.cos(a), cy + r * 1.45 * math.sin(a)))
    els = [E(puas, color=luz(color, -0.3), ancho=max(4, r * 0.1), cue=cue, capa=capa, anim=anim, temb=0)]
    for p in puntas:
        els += esfera(p[0], p[1], r * 0.14, luz(color, 0.2), cue=cue, capa=capa, anim=anim, borde=False, brillo=False)
    els += esfera(cx, cy, r, color, cue=cue, capa=capa + 1, anim=anim)
    return els


def globulo(cx, cy, r=110, cue=None, capa=0, anim=None):
    th = np.linspace(0, 2 * math.pi, 120)
    rr = r * (1 + 0.06 * np.sin(7 * th))
    forma = np.c_[cx + rr * np.cos(th), cy + rr * np.sin(th)]
    return [
        S(forma, ("radial", (cx - r * 0.3, cy - r * 0.3), r * 1.4, ["#f3e8ff", GLOBULO, "#9d4edd"]), cue=cue,
          capa=capa, anim=anim),
        S(ell(cx + r * 0.1, cy + r * 0.05, r * 0.38, r * 0.3), "#7b2cbf", alfa=160, cue=cue, capa=capa + 1, anim=anim),
        L([np.vstack([forma, forma[:1]])], cue=cue, capa=capa + 2, anim=anim),
    ]


def anticuerpo(x, y, s=1.0, ang=0.0, cue=None, capa=5, anim=None, delay=0.0):
    a = math.radians(ang)
    def p(dx, dy):
        return (x + (dx * math.cos(a) - dy * math.sin(a)) * s, y + (dx * math.sin(a) + dy * math.cos(a)) * s)
    tr = [np.array([p(0, 60), p(0, 0)]), np.array([p(0, 0), p(-35, -45)]), np.array([p(0, 0), p(35, -45)])]
    return E(tr, color=ANTI, ancho=12 * s, cue=cue, capa=capa, anim=anim, delay=delay, temb=0)


def vaca(cx, base, s=1.0, cue=None):
    k = s
    cuerpo = rect(cx - 220 * k, base - 330 * k, 400 * k, 190 * k, r=80 * k)[0]
    cabeza = rect(cx + 150 * k, base - 400 * k, 150 * k, 150 * k, r=60 * k)[0]
    morro = ell(cx + 240 * k, base - 280 * k, 70 * k, 45 * k)
    patas = [rect(cx + dx * k, base - 170 * k, 40 * k, 170 * k, r=14 * k)[0] for dx in (-190, -110, 50, 120)]
    manchas = [ell(cx - 100 * k, base - 260 * k, 60 * k, 40 * k), ell(cx + 40 * k, base - 290 * k, 50 * k, 35 * k),
               ell(cx - 30 * k, base - 200 * k, 40 * k, 25 * k)]
    return [
        sombra(cx + 20, base + 6, 250 * k, 26 * k, cue=cue),
        S(patas, ("lineal", (0, base - 170 * k), (0, base), ["#ffffff", "#adb5bd"]), cue=cue, capa=1),
        S(cuerpo, ("lineal", (0, base - 330 * k), (0, base - 140 * k), ["#ffffff", "#dee2e6"]), cue=cue, capa=2),
        S(manchas, "#212529", cue=cue, capa=3),
        S(cabeza, ("lineal", (0, base - 400 * k), (0, base - 250 * k), ["#ffffff", "#dee2e6"]), cue=cue, capa=4),
        S(morro, "#ffc2d1", cue=cue, capa=5),
        E(arco(cx + 190 * k, base - 400 * k, 30 * k, 200, 300) + arco(cx + 260 * k, base - 400 * k, 30 * k, 240, 340),
          color="#e9c46a", ancho=10 * k, cue=cue, capa=5),
        *esfera(cx + 205 * k, base - 345 * k, 9 * k, "#212529", cue=cue, capa=6, borde=False),
        L(patas + [cuerpo, cabeza, morro], cue=cue, capa=6),
    ]


def escenas():
    e1 = Escena(
        "¿Sabías que la palabra vacuna viene de vaca? La historia es fascinante. Pero primero: ¿cómo funciona "
        "una vacuna?",
        vaca(500, 1300, 1.0, cue="vaca") + [
            T("VACUNA", (540, 520), tam=130, color=AZUL, cue="vacuna", fuente="Nunito-ExtraBold.ttf"),
            T("= vaca", (540, 650), tam=100, color="#495057", cue="vaca"),
        ],
    )

    e2 = Escena(
        "Tu cuerpo tiene un ejército de defensas: los glóbulos blancos. Pero ante un microbio nuevo, tardan en "
        "reaccionar.",
        globulo(300, 1000, cue="defensas") + globulo(470, 1240, 90, cue="ejército") + virus(800, 900, 70, cue="microbio")
        + reloj(800, 1300, 100, h=10, m=0, cue="tardan",
                anim_agujas={"tipo": "girar", "cue": "tardan", "vel": 40, "pivot": (800, 1300)}) + [
            T("glóbulos blancos", (380, 600), tam=80, color="#7b2cbf", cue="glóbulos"),
            T("¿y este quién es?", (800, 700), tam=62, color=VIRUS, cue="nuevo"),
        ],
    )

    cartel = rect(260, 680, 560, 700, r=20)[0]
    e3 = Escena(
        "Una vacuna es como un cartel de se busca: le enseña a tus defensas cómo es el enemigo, sin ponerte enfermo.",
        [
            S(cartel + np.array([14, 22]), "#000000", alfa=45, blur=16, capa=-1, cue="cartel"),
            S(cartel, ("lineal", (0, 680), (0, 1380), ["#fefae0", "#e9d8a6"]), cue="cartel", capa=1),
            L([cartel], cue="cartel", capa=2),
            T("SE BUSCA", (540, 770), tam=95, color="#7f5539", cue="busca", fuente="Nunito-ExtraBold.ttf"),
            *virus(540, 1040, 110, cue="enemigo", capa=3),
            T("¡sin ponerte enfermo!", (540, 1500), tam=82, color=VERDE, cue="enfermo"),
        ],
    )

    e4 = Escena(
        "Tus defensas fabrican anticuerpos: unas piezas diminutas con forma de Y, que se enganchan al microbio.",
        virus(540, 1000, 120, cue="microbio") + [
            anticuerpo(540 + 230 * math.cos(math.radians(a)), 1000 + 230 * math.sin(math.radians(a)), 1.2,
                       ang=a - 90, cue="enganchan", delay=0.08 * i)
            for i, a in enumerate(range(0, 360, 45))
        ] + [
            anticuerpo(200, 620, 1.5, cue="anticuerpos"),
            T("anticuerpos", (540, 560), tam=95, color=ANTI, cue="anticuerpos"),
            T("forma de Y", (540, 1450), tam=95, color=ANTI, cue="forma"),
        ],
    )

    rapido = np.array([(160, 1350), (300, 1340), (360, 1000), (420, 900), (600, 920), (900, 1300)])
    lento = np.array([(160, 1350), (500, 1340), (650, 1200), (900, 1300)])
    e5 = Escena(
        "Y lo más importante: guardan memoria. Si un día llega el microbio de verdad, lo reconocen, y actúan mucho "
        "más rápido.",
        globulo(260, 700, 90, cue="memoria") + [
            T("memoria", (520, 700), tam=95, color="#7b2cbf", cue="memoria"),
            E([np.array([(140, 1380), (940, 1380)]), np.array([(140, 1380), (140, 860)])], color="#868e96", ancho=5,
              cue="llega", capa=1),
            E(curva(lento.tolist()), color="#adb5bd", ancho=8, cue="llega", capa=2),
            E(curva(rapido.tolist()), color=VERDE, ancho=10, cue="reconocen", capa=3),
            T("sin vacuna", (780, 1180), tam=56, color="#868e96", cue="llega"),
            T("con vacuna: ¡rápido!", (600, 860), tam=60, color=VERDE, cue="rápido"),
        ],
    )

    e6 = Escena(
        "La primera vacuna la creó Edward Jenner, en mil setecientos noventa y seis, contra la viruela. Usó la viruela "
        "de las vacas. Por eso se llama vacuna.",
        vaca(520, 1350, 0.9, cue="vacas") + [
            T("1796", (540, 520), tam=150, color=ROJO, cue="noventa"),
            T("Edward Jenner", (540, 650), tam=82, cue="Jenner"),
            T("vacca = vaca", (540, 1480), tam=88, color=AZUL, cue="llama"),
        ],
    )

    e7 = Escena(
        "Y gracias a las vacunas, en mil novecientos ochenta, la viruela se declaró erradicada de todo el planeta.",
        tierra(540, 1030, 260, cue="vacunas") + [
            T("1980", (540, 560), tam=150, color=VERDE, cue="ochenta"),
            check(800, 800, tam=1.4, cue="erradicada"),
            T("¡viruela erradicada!", (540, 1450), tam=88, color=VERDE, cue="erradicada"),
        ],
    )

    e8 = pregunta("¿Sabías que la palabra vacuna viene de vaca? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
