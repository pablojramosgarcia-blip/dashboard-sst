"""Una chispa sin pilas: el cristal piezoeléctrico del mechero."""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "012-mechero"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Tu mechero hace chispas SIN pilas ⚡🔥",
    "Al pulsar el botón, un martillito golpea un cristal de cuarzo que genera miles de voltios: es el efecto "
    "piezoeléctrico, descubierto por los hermanos Curie en 1880. La chispa enciende el gas butano. 🔥\n\n"
    "¿Qué otro objeto crees que usa este truco? Te leo 👇",
    ["mechero", "encendedor", "piezoeléctrico", "física", "cómo funciona"],
    "Tu mechero hace chispas SIN pilas ⚡🔥 El secreto es un cristal 💎 👇",
)
MORADO = "#9b5de5"


def llama(x, base, s=1.0, cue=None, capa=10, delay=0.0):
    a = {"tipo": "vibrar", "cue": cue or 0.0, "amp": 3 * s, "freq": 6}
    ext = curva([(x - 32 * s, base), (x - 40 * s, base - 70 * s), (x - 10 * s, base - 150 * s), (x, base - 210 * s),
                 (x + 10 * s, base - 150 * s), (x + 40 * s, base - 70 * s), (x + 32 * s, base)])[0]
    inte = curva([(x - 16 * s, base), (x - 20 * s, base - 45 * s), (x, base - 110 * s), (x + 20 * s, base - 45 * s),
                  (x + 16 * s, base)])[0]
    return [
        S(ell(x, base - 90 * s, 90 * s, 140 * s), "#ffba08", alfa=70, blur=40 * s, cue=cue, delay=delay,
          capa=capa - 1, anim=a),
        S(ext, ("lineal", (0, base), (0, base - 210 * s), ["#3a86ff", "#ff9f1c", "#ffd60a", "#fff3b0"],
                [0, 0.18, 0.55, 1]), cue=cue, delay=delay, capa=capa, anim=a),
        S(inte, ("lineal", (0, base), (0, base - 110 * s), ["#4cc9f0", "#fff3b0"]), cue=cue, delay=delay,
          capa=capa + 1, anim=a),
    ]


def mechero(cx, s=1.0, cue=None, nivel=0.55, interior=False, color="#e63946"):
    """Mechero visto de frente; el cuerpo es translúcido y deja ver el líquido."""
    x0, x1 = cx - 130 * s, cx + 130 * s
    y_cab, y_cue, y_fin = 620, 760, 1400
    cuerpo = rect(x0, y_cue, x1 - x0, y_fin - y_cue, r=40 * s)[0]
    cabeza = rect(x0 + 6, y_cab, x1 - x0 - 12, y_cue - y_cab + 10, r=14)[0]
    liquido_top = y_fin - (y_fin - y_cue) * nivel
    els = [
        S(ell(cx + 10, y_fin + 20, 170 * s, 26 * s), "#000000", alfa=55, blur=16, cue=cue, capa=-2),
        S(cuerpo, ("lineal", (x0, 0), (x1, 0), [luz(color, 0.35), color, luz(color, -0.4)]), cue=cue, capa=0,
          alfa=150),
        S(rect(x0 + 14, liquido_top, x1 - x0 - 28, y_fin - liquido_top - 14, r=30 * s)[0],
          ("lineal", (0, liquido_top), (0, y_fin), [luz(color, -0.1), luz(color, -0.5)]), cue=cue, capa=1,
          alfa=200),
        S(rect(x0 + 30, y_cue + 30, 26, y_fin - y_cue - 80, r=13)[0], "#ffffff", alfa=110, cue=cue, capa=2),
        S(cabeza, ("lineal", (x0, 0), (x1, 0), ["#f8f9fa", "#adb5bd", "#6c757d"]), cue=cue, capa=3),
        S([ell(x, y, 10, 10) for x in range(int(x0 + 40), int(x1 - 20), 40) for y in (660, 700)], "#495057",
          cue=cue, capa=4),
        S(rect(cx + 10 * s, 590, 130 * s, 36, r=12)[0], ("lineal", (0, 590), (0, 626), ["#495057", "#111111"]),
          cue=cue, capa=5),
        L([cuerpo, cabeza], cue=cue, capa=6),
    ]
    burb = [ell(cx + dx, liquido_top + dy, 8, 8) for dx, dy in [(-40, 60), (20, 120), (60, 40), (-10, 200)]]
    els.append(L(burb, cue=cue, capa=6, color="#ffffff"))
    if interior:
        els.append(E(linea((cx - 60 * s, 1360), (cx - 60 * s, 630)), color="#adb5bd", ancho=10, cue=cue, capa=4,
                     temb=0))
        els.append(S(rect(cx + 30 * s, 680, 80 * s, 60, r=8)[0], "#343a40", cue=cue, capa=5))
    return els


def cristal(cx, cy, s=1.0, cue=None, capa=10, anim=None):
    caras = [
        np.array([(cx - 60 * s, cy - 90 * s), (cx, cy - 120 * s), (cx + 60 * s, cy - 90 * s), (cx, cy - 60 * s)]),
        np.array([(cx - 60 * s, cy - 90 * s), (cx, cy - 60 * s), (cx, cy + 120 * s), (cx - 60 * s, cy + 90 * s)]),
        np.array([(cx, cy - 60 * s), (cx + 60 * s, cy - 90 * s), (cx + 60 * s, cy + 90 * s), (cx, cy + 120 * s)]),
    ]
    return [
        S(caras[0], "#e0c3fc", cue=cue, capa=capa, anim=anim),
        S(caras[1], ("lineal", (cx - 60 * s, 0), (cx, 0), ["#cdb4db", MORADO]), cue=cue, capa=capa, anim=anim),
        S(caras[2], ("lineal", (cx, 0), (cx + 60 * s, 0), ["#7b2cbf", "#5a189a"]), cue=cue, capa=capa, anim=anim),
        L([np.vstack([c, c[:1]]) for c in caras], cue=cue, capa=capa + 1, anim=anim),
    ]


def escenas():
    e1 = Escena(
        "Tu mechero hace una chispa sin pilas, sin batería y sin enchufe. El truco está escondido en un cristal.",
        mechero(540) + llama(460, 600, 1.0, cue="chispa") + [
            T("¿sin pilas?", (540, 1500), tam=110, color=ROJO, cue="pilas"),
        ],
    )

    burbujas = [ell(500 + dx, 1100 + dy, 9, 9) for dx, dy in [(-30, 40), (40, 120), (0, 200), (60, -20)]]
    e2 = Escena(
        "Dentro hay gas butano. Está tan apretado que se vuelve líquido: por eso lo ves así en los mecheros "
        "transparentes.",
        mechero(540, nivel=0.65) + [
            T("butano", (840, 1150), tam=90, color="#9d0208", cue="butano"),
            E(flecha((760, 1150), (660, 1150), cabeza=24), color="#9d0208", ancho=7, cue="butano", capa=10),
            T("¡líquido!", (540, 520), tam=110, color=AZUL, cue="líquido"),
            L(burbujas, cue="apretado", capa=10, color="#ffffff"),
        ],
    )

    gas = []
    for k in range(4):
        gas += curva([(470 + 6 * k, 600 - 10 * k), (450 + 14 * k, 540 - 20 * k), (480 + 8 * k, 480 - 26 * k)])
    e3 = Escena(
        "Al pulsar el botón, pasan dos cosas a la vez. La primera: se abre una válvula, y sale un chorrito de gas.",
        mechero(540, interior=True) + [
            E(flecha((640, 520), (640, 585), cabeza=26), color=ROJO, ancho=9, cue="pulsar", capa=10),
            E(gas, color="#90e0ef", ancho=7, cue="gas", capa=10),
            T("válvula", (220, 900), tam=78, color="#495057", cue="válvula"),
            E(flecha((290, 900), (470, 900), cabeza=24), color="#495057", ancho=6, cue="válvula", capa=10),
            T("gas", (300, 500), tam=90, color="#0096c7", cue="gas"),
        ],
    )

    golpe = {"tipo": "mover", "cue": "golpea", "dx": 0, "dy": 70, "dur": 0.25, "rebote": True}
    martillo = rect(470, 820, 140, 70, r=12)[0]
    muelle = [(540, 700)]
    for i in range(1, 8):
        muelle.append((540 + (20 if i % 2 else -20), 700 + i * 16))
    estrella = []
    for k in range(8):
        a = np.radians(k * 45)
        estrella += linea((540 + 50 * np.cos(a), 960 + 50 * np.sin(a)), (540 + 90 * np.cos(a), 960 + 90 * np.sin(a)))
    e4 = Escena(
        "La segunda: un pequeño martillo, empujado por un muelle, golpea de golpe un cristal de cuarzo.",
        [
            E([np.array(muelle)], color="#868e96", ancho=8, cue="muelle", capa=2, temb=0, anim=golpe),
            S(martillo, ("lineal", (0, 820), (0, 890), ["#adb5bd", "#495057"]), cue="martillo", capa=3, anim=golpe),
            L([martillo], cue="martillo", capa=4, anim=golpe),
            *cristal(540, 1130, 1.3, cue="cristal"),
            E(estrella, color="#ffba08", ancho=7, cue="golpea", delay=0.2, capa=12),
            T("martillo", (840, 840), tam=78, color="#495057", cue="martillo"),
            T("cuarzo", (540, 1400), tam=100, color=MORADO, cue="cuarzo"),
        ],
    )

    cargas = []
    for k in range(4):
        cargas.append(T("+", (420, 1010 + k * 60), tam=70, color=ROJO, cue="genera"))
        cargas.append(T("–", (660, 1010 + k * 60), tam=70, color=AZUL, cue="genera"))
    e5 = Escena(
        "Ese cristal es piezoeléctrico: cuando lo aprietas de golpe, genera electricidad. ¡Miles de voltios!",
        cristal(540, 1100, 1.3, cue="cristal") + cargas + [
            T("piezoeléctrico", (540, 560), tam=95, color=MORADO, cue="piezoeléctrico"),
            T("¡miles de voltios!", (540, 1440), tam=100, color="#f77f00", cue="Miles"),
        ],
    )

    chispa = [np.array([(420, 620), (450, 600), (430, 585), (470, 560)])]
    e6 = Escena(
        "Esa electricidad salta en forma de chispa, justo al lado del gas. Y se enciende la llama.",
        mechero(540) + [
            E(chispa, color="#4cc9f0", ancho=8, cue="chispa", capa=12),
            S(ell(445, 590, 50, 50), "#90e0ef", alfa=120, blur=20, cue="chispa", capa=11),
            *llama(460, 600, 1.1, cue="enciende"),
            T("¡chispa!", (240, 520), tam=100, color="#0096c7", cue="chispa"),
            T("¡llama!", (780, 450), tam=110, color="#f77f00", cue="llama"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("chispa", 470, 700, 1.5), ("llama", 540, 900, 1.05)],
    )

    e7 = Escena(
        "Este efecto lo descubrieron los hermanos Pierre y Jacques Curie, en mil ochocientos ochenta. "
        "Años después, Pierre se casaría con Marie Curie.",
        cristal(540, 1150, 1.0, cue="efecto") + [
            T("1880", (540, 560), tam=150, color=ROJO, cue="ochenta"),
            T("Pierre y Jacques Curie", (540, 700), tam=78, cue="Pierre"),
            T("…y Marie Curie", (540, 1420), tam=88, color=MORADO, cue="Marie"),
        ],
    )

    e8 = pregunta("¿Qué otro objeto de tu casa crees que usa este mismo truco? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
