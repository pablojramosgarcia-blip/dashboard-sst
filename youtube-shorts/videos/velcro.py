"""El velcro: un invento nacido de un paseo con un perro."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, cta, ell, metadatos, persona, pregunta)

SLUG = "008-velcro"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "El velcro se inventó gracias a un PERRO 🐕🌿",
    "En 1941, George de Mestral volvió de pasear por los Alpes con su perro lleno de cardos. Al mirarlos al "
    "microscopio descubrió miles de ganchitos… y así nació el velcro (velours + crochet). Hasta la NASA lo usó "
    "en las misiones Apolo. 🚀\n\n¿Qué otro invento crees que nació por accidente? Te leo 👇",
    ["velcro", "inventos", "inventos por accidente", "historia", "curiosidades"],
    "El velcro se inventó gracias a un PERRO 🐕🌿 ¿Conocías la historia? 👇",
)
MARRON_P, CARDO = "#b07d4f", "#8a9a5b"


def cardo(cx, cy, r, cue=None, capa=0, anim=None):
    puas = []
    for k in range(18):
        a = math.radians(k * 20)
        p0 = (cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a))
        p1 = (cx + r * 1.45 * math.cos(a), cy + r * 1.45 * math.sin(a))
        g = (p1[0] + r * 0.18 * math.cos(a + 1.9), p1[1] + r * 0.18 * math.sin(a + 1.9))
        puas.append(np.array([p0, p1, g]))
    return [E(puas, color="#6b7d3a", ancho=max(3, r * 0.09), cue=cue, capa=capa, anim=anim, temb=0.3, vel=4000),
            *esfera(cx, cy, r, CARDO, cue=cue, capa=capa + 1, anim=anim)]


def perro(cx, base, s=1.0, cue=None, capa=1):
    k = s
    cuerpo = rect(cx - 150 * k, base - 230 * k, 280 * k, 120 * k, r=60 * k)[0]
    els = [S(ell(cx, base + 5, 170 * k, 20 * k), "#000000", alfa=55, blur=10, cue=cue, capa=capa - 1)]
    for dx in (-120, -60, 50, 100):
        pata = rect(cx + dx * k - 16 * k, base - 140 * k, 32 * k, 140 * k, r=14 * k)[0]
        els.append(S(pata, ("lineal", (cx + dx * k - 16 * k, 0), (cx + dx * k + 16 * k, 0),
                            [luz(MARRON_P, 0.2), luz(MARRON_P, -0.25)]), cue=cue, capa=capa))
        els.append(L([pata], cue=cue, capa=capa, ancho=4, vel=3600))
    els.append(E(curva([(cx - 145 * k, base - 200 * k), (cx - 200 * k, base - 260 * k), (cx - 215 * k, base - 320 * k)]),
                 color=luz(MARRON_P, -0.2), ancho=18 * k, cue=cue, capa=capa, temb=0.5))
    els.append(S(cuerpo, ("lineal", (0, base - 230 * k), (0, base - 110 * k), [luz(MARRON_P, 0.3), MARRON_P,
                                                                                luz(MARRON_P, -0.3)]),
                 cue=cue, capa=capa + 1))
    els.append(L([cuerpo], cue=cue, capa=capa + 1, ancho=5))
    hx, hy = cx + 160 * k, base - 280 * k
    els += esfera(hx, hy, 70 * k, MARRON_P, cue=cue, capa=capa + 2)
    els.append(S(ell(hx + 70 * k, hy + 22 * k, 50 * k, 32 * k), "#e6ccb2", cue=cue, capa=capa + 3))
    els.append(L([ell(hx + 70 * k, hy + 22 * k, 50 * k, 32 * k)], cue=cue, capa=capa + 3, ancho=4))
    els += esfera(hx + 115 * k, hy + 12 * k, 15 * k, "#212529", cue=cue, capa=capa + 4, borde=False)
    els.append(S(ell(hx - 30 * k, hy + 15 * k, 28 * k, 60 * k, rot=15), luz(MARRON_P, -0.35), cue=cue,
                 capa=capa + 4))
    els += esfera(hx + 22 * k, hy - 18 * k, 9 * k, "#212529", cue=cue, capa=capa + 4, borde=False, brillo=False)
    return els


def montaña(cx, base, ancho, alto, color, capa=0, cue=None):
    izq = np.array([(cx - ancho, base), (cx, base - alto), (cx + ancho * 0.1, base)])
    der = np.array([(cx + ancho * 0.1, base), (cx, base - alto), (cx + ancho, base)])
    nieve = np.array([(cx - ancho * 0.25, base - alto * 0.75), (cx, base - alto), (cx + ancho * 0.25, base - alto * 0.75),
                      (cx + ancho * 0.1, base - alto * 0.7), (cx, base - alto * 0.78), (cx - ancho * 0.12, base - alto * 0.7)])
    return [
        S(izq, ("lineal", (cx - ancho, 0), (cx, 0), [luz(color, 0.25), color]), capa=capa, cue=cue),
        S(der, ("lineal", (cx, 0), (cx + ancho, 0), [luz(color, -0.25), luz(color, -0.45)]), capa=capa, cue=cue),
        S(nieve, "#ffffff", capa=capa, cue=cue),
        L([np.array([(cx - ancho, base), (cx, base - alto), (cx + ancho, base)])], vel=2600, capa=capa, cue=cue),
    ]


def gancho(x, y, alto, s=1.0, abajo=True):
    d = 1 if abajo else -1
    return curva([(x, y), (x, y + d * alto * 0.7), (x + 14 * s, y + d * alto), (x + 30 * s, y + d * alto * 0.8),
                  (x + 26 * s, y + d * alto * 0.6)], n=8)


def tira(iso, x, y, z, w, d, h, color, cue=None, capa=0, anim=None):
    return iso.caja(x, y, z, w, d, h, color, cue=cue, capa=capa, anim=anim)


def escenas():
    # 1 · gancho
    ia = Iso(330, 760)
    e1 = Escena(
        "Uno de los inventos más útiles del mundo nació de un paseo con un perro, y unas plantas muy pegajosas.",
        [
            *ia.caja(0, 0, 0, 420, 140, 22, "#adb5bd"),
            *ia.caja(0, 0, 22, 420, 140, 22, "#343a40"),
            T("VELCRO", (560, 600), tam=130, color=ROJO, cue="inventos", fuente="Nunito-ExtraBold.ttf"),
            *perro(380, 1420, 1.0, cue="perro"),
            *cardo(830, 1250, 70, cue="plantas"),
            *cardo(900, 1400, 50, cue="pegajosas"),
        ],
    )

    # 2 · 1941, George de Mestral en los Alpes
    bandera = rect(820, 520, 140, 100, r=8)[0]
    e2 = Escena(
        "En mil novecientos cuarenta y uno, el ingeniero suizo George de Mestral volvió de pasear por los Alpes "
        "con su perro.",
        montaña(280, 1100, 330, 450, "#8d99ae", cue="Alpes") + montaña(720, 1100, 380, 580, "#6c757d", capa=1,
                                                                        cue="Alpes") + [
            S(np.array([(0, 1100), (1080, 1100), (1080, 1180), (0, 1180)]), ("lineal", (0, 1100), (0, 1180),
                                                                             ["#95d5b2", "#52b788"]), capa=2),
            T("1941", (300, 560), tam=150, color=ROJO, cue="cuarenta"),
            S(bandera, "#e63946", cue="suizo", capa=3),
            S([np.array([(880, 540), (900, 540), (900, 600), (880, 600)]),
               np.array([(860, 560), (920, 560), (920, 580), (860, 580)])], "#ffffff", cue="suizo", capa=4),
            L([bandera], cue="suizo", capa=4),
            *persona(330, 1490, alto=520, camisa="#2a9d8f", pantalon="#6c584c", cue="George", capa=5,
                     pelo="#6c584c"),
            T("George de Mestral", (330, 1565), tam=72, cue="Mestral"),
            *perro(720, 1480, 0.75, cue="perro", capa=5),
        ],
    )

    # 3 · cardos por todas partes
    pegados = [(260, 1180), (330, 1150), (420, 1170), (500, 1160), (300, 1260), (450, 1250), (590, 1050),
               (620, 1110), (200, 1210)]
    e3 = Escena(
        "Su perro y su ropa estaban llenos de cardos: unas bolitas de semillas que se pegaban a todo.",
        perro(400, 1450, 1.35) + [
            *[x for (cx, cy) in pegados for x in cardo(cx, cy, 22, cue="cardos", capa=20)],
            *cardo(800, 700, 90, cue="bolitas", capa=10),
            T("cardo", (800, 890), tam=95, color="#6b7d3a", cue="bolitas"),
            T("¡se pegan a todo!", (540, 1590), tam=85, color=ROJO, cue="pegaban"),
        ],
    )

    # 4 · microscopio y ganchitos
    lente = (720, 920)
    ganchos_g = []
    for k in range(7):
        x = lente[0] - 170 + k * 50
        ganchos_g += gancho(x, lente[1] + 120, 170, s=1.6, abajo=False)
    e4 = Escena(
        "En vez de enfadarse, puso un cardo bajo el microscopio. Y descubrió el truco: estaba cubierto de miles "
        "de ganchitos diminutos.",
        [
            sombra(260, 1395, 170, 26, cue="microscopio"),
            *disco(260, 1350, 160, 45, 30, "#343a40", cue="microscopio", capa=1),
            E(curva([(330, 1340), (380, 1200), (360, 1000), (300, 860)]), color="#495057", ancho=40, cue="microscopio",
              capa=2, temb=0.4),
            *disco(250, 1180, 110, 30, 16, "#adb5bd", cue="microscopio", capa=3),
            *cilindro(250, 760, 48, 16, 330, "#e9ecef", cue="microscopio", capa=4),
            *cilindro(250, 720, 30, 10, 50, "#343a40", cue="microscopio", capa=5),
            *cardo(250, 1150, 26, cue="cardo", capa=6),
            E(linea((300, 760), (560, 760)) + linea((300, 1100), (560, 1080)), color="#adb5bd", ancho=4,
              cue="truco", capa=6),
            S(ell(lente[0], lente[1], 250, 250), ("radial", (lente[0] - 60, lente[1] - 60), 300,
                                                 ["#ffffff", "#e9f5db"]), cue="truco", capa=7),
            S(np.array([(lente[0] - 210, lente[1] + 120), (lente[0] + 210, lente[1] + 120),
                        (lente[0] + 170, lente[1] + 180), (lente[0] - 170, lente[1] + 180)]), CARDO, cue="truco",
              capa=8),
            E(ganchos_g, color="#6b7d3a", ancho=10, cue="ganchitos", capa=9, temb=0.4),
            L([ell(lente[0], lente[1], 250, 250)], cue="truco", capa=10, ancho=12),
            T("¡miles de ganchitos!", (720, 1260), tam=82, color=ROJO, cue="miles"),
        ],
    )

    # 5 · ganchos y rizos
    gs, rs = [], []
    for k in range(8):
        x = 170 + k * 95
        gs += gancho(x, 850, 190, s=2.0, abajo=True)
        rs += arco(x + 30, 1110, 55, 180, 360)
    e5 = Escena(
        "Esos ganchos se enganchaban en los pelos del perro, y en los hilos de la ropa, que forman pequeños rizos.",
        [
            S(rect(120, 790, 840, 60, r=10)[0], ("lineal", (0, 790), (0, 850), ["#495057", "#212529"]), capa=1,
              cue="ganchos"),
            E(gs, color="#212529", ancho=11, cue="ganchos", capa=2, temb=0.4),
            S(rect(120, 1110, 840, 60, r=10)[0], ("lineal", (0, 1110), (0, 1170), ["#ced4da", "#868e96"]), capa=1,
              cue="hilos"),
            E(rs, color="#868e96", ancho=10, cue="rizos", capa=3, temb=0.4),
            T("ganchos", (540, 700), tam=95, color="#212529", cue="ganchos"),
            T("rizos", (540, 1270), tam=95, color="#6c757d", cue="rizos"),
        ],
    )

    # 6 · las dos cintas
    it = Iso(300, 820)
    tirar = {"tipo": "giro_a", "cue": "tirar", "ang": -18, "dur": 0.6, "pivot": it.p(70, 70, 30)}
    e6 = Escena(
        "Así que copió la idea: una cinta con ganchos, y otra con rizos. Al juntarlas, se agarran. "
        "Y al tirar, se sueltan con ese ruidito tan típico.",
        [
            S(it.pts([(-20, -20, 0), (520, -20, 0), (520, 170, 0), (-20, 170, 0)]), "#000000", alfa=50, blur=18,
              capa=-5, cue="rizos"),
            *tira(it, 0, 0, 0, 500, 140, 26, "#ced4da", cue="rizos", capa=1),
            *tira(it, 70, 0, 30, 430, 140, 26, "#343a40", cue="ganchos", capa=3, anim=tirar),
            T("ganchos", (300, 600), tam=80, color="#212529", cue="ganchos"),
            T("rizos", (820, 1180), tam=80, color="#6c757d", cue="rizos"),
            T("¡se agarran!", (540, 1340), tam=95, color=VERDE, cue="agarran"),
            T("¡rrriiip!", (790, 640), tam=120, color=ROJO, cue="ruidito"),
        ],
    )

    # 7 · patente y nombre
    papel = rect(150, 560, 300, 380, r=10)[0]
    e7 = Escena(
        "Lo patentó en mil novecientos cincuenta y cinco, y lo llamó velcro: de velours, que es terciopelo "
        "en francés, y crochet, que es gancho.",
        [
            S(rect(162, 575, 300, 380, r=10)[0], "#000000", alfa=50, blur=12, capa=0, cue="patentó"),
            S(papel, ("lineal", (0, 560), (0, 940), ["#fffdf5", "#f1e3d3"]), cue="patentó", capa=1),
            L([papel] + [np.array([(190, y), (410, y)]) for y in range(620, 860, 40)], cue="patentó", capa=2,
              ancho=4, vel=3600),
            *esfera(390, 880, 38, ROJO, cue="patentó", capa=3),
            T("1955", (760, 700), tam=150, color=ROJO, cue="cincuenta"),
            T("VEL", (305, 1150), tam=170, color=AZUL, cue="velours", fuente="Nunito-ExtraBold.ttf"),
            T("+", (540, 1150), tam=150, cue="velours"),
            T("CRO", (775, 1150), tam=170, color=VERDE, cue="crochet", fuente="Nunito-ExtraBold.ttf"),
            T("velours", (305, 1290), tam=70, color=AZUL, cue="velours"),
            T("= terciopelo", (305, 1370), tam=62, color="#495057", cue="terciopelo"),
            T("crochet", (775, 1290), tam=70, color=VERDE, cue="crochet"),
            T("= gancho", (775, 1370), tam=62, color="#495057", cue="gancho"),
        ],
    )

    # 8 · NASA, misiones Apolo
    flota1 = {"tipo": "vibrar", "cue": "flotando", "amp": 16, "freq": 0.6}
    flota2 = {"tipo": "vibrar", "cue": "flotando", "amp": 18, "freq": 0.5, "fase": 2}
    panel = rect(620, 820, 330, 520, r=20)[0]
    taza = cilindro(560, 1190, 45, 14, 80, "#f4a261", cue="cosas", capa=6)
    e8 = Escena(
        "Hasta la NASA lo usó en las misiones Apolo, para que las cosas no salieran flotando dentro de la nave.",
        [
            *esfera(300, 860, 190, "#f8f9fa", cue="NASA", capa=1),
            S(ell(300, 880, 140, 110), ("lineal", (180, 780), (420, 980), ["#ffe066", "#d4a017", "#7f5539"]),
              cue="NASA", capa=2),
            S(ell(250, 840, 40, 25, rot=-30), "#ffffff", alfa=160, cue="NASA", capa=3),
            L([ell(300, 880, 140, 110)], cue="NASA", capa=3),
            T("Apolo", (300, 1130), tam=110, color=AZUL, cue="Apolo"),
            S(panel, ("lineal", (620, 0), (950, 0), ["#dee2e6", "#adb5bd"]), cue="cosas", capa=4),
            L([panel], cue="cosas", capa=5),
            S([rect(700, 900, 60, 40, r=6)[0], rect(820, 1050, 60, 40, r=6)[0], rect(700, 1200, 60, 40, r=6)[0]],
              "#343a40", cue="cosas", capa=5),
            E(linea((650, 920), (790, 920)), color="#3a86ff", ancho=14, cue="cosas", capa=7, anim=flota1),
            *[setattr(x, "anim", flota2) or x for x in taza],
            E(curva([(820, 1100), (850, 1060), (900, 1030)]), color="#868e96", ancho=12, cue="cosas", capa=7,
              anim=flota1),
            T("¡pegado con velcro!", (540, 1480), tam=82, color=ROJO, cue="flotando"),
        ],
    )

    e9 = pregunta("¿Qué otro invento crees que nació por accidente? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, e9, cta()]
