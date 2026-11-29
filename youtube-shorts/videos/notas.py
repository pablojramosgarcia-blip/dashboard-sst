"""Las notas adhesivas: un pegamento que pegaba fatal."""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, cilindro, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta, reloj)

REALISTA = True
SLUG = "029-notas-adhesivas"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Las notas adhesivas nacieron de un pegamento FALLIDO 📝",
    "En 1968, Spencer Silver buscaba un pegamento súper fuerte… y le salió uno flojísimo. Años después, Art Fry lo "
    "usó para que no se le cayeran los marcapáginas del libro del coro. ¿Y el amarillo? ¡Casualidad! 💛\n\n"
    "¿Para qué las usas tú? Te leo 👇",
    ["notas adhesivas", "inventos", "inventos por accidente", "historia", "curiosidades"],
    "Las notas adhesivas nacieron de un pegamento FALLIDO 📝 👇",
)
AMAR = "#ffe14d"


def nota(cx, cy, l=200, color=AMAR, cue=None, capa=0, rot=0, anim=None):
    import math
    a = math.radians(rot)
    def p(dx, dy):
        return (cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a))
    cuad = np.array([p(-l / 2, -l / 2), p(l / 2, -l / 2), p(l / 2, l / 2 - 18), p(l / 2 - 24, l / 2), p(-l / 2, l / 2)])
    franja = np.array([p(-l / 2, -l / 2), p(l / 2, -l / 2), p(l / 2, -l / 2 + l * 0.18), p(-l / 2, -l / 2 + l * 0.18)])
    return [
        S(cuad + np.array([8, 14]), "#000000", alfa=40, blur=10, cue=cue, capa=capa - 1, anim=anim),
        S(cuad, ("lineal", (0, cy - l / 2), (0, cy + l / 2), [luz(color, 0.2), color, luz(color, -0.12)]), cue=cue,
          capa=capa, anim=anim),
        S(franja, luz(color, -0.08), alfa=120, cue=cue, capa=capa, anim=anim),
        L([np.vstack([cuad, cuad[:1]])], cue=cue, capa=capa + 1, anim=anim),
    ]


def libro(cx, cy, cue=None, capa=0):
    izq = curva([(cx, cy - 230), (cx - 160, cy - 260), (cx - 330, cy - 230), (cx - 330, cy + 230), (cx - 160, cy + 200),
                 (cx, cy + 230)])[0]
    der = izq * np.array([-1, 1]) + np.array([2 * cx, 0])
    lineas = []
    for k in range(7):
        y = cy - 170 + k * 52
        lineas += [np.array([(cx - 290, y), (cx - 40, y)]), np.array([(cx + 40, y), (cx + 290, y)])]
    return [
        S(np.vstack([izq, der[::-1]]) + np.array([12, 22]), "#000000", alfa=40, blur=16, cue=cue, capa=capa - 1),
        S([izq, der], ("lineal", (cx - 330, 0), (cx + 330, 0), ["#fffdf5", "#f1e3d3", "#fffdf5"]), cue=cue, capa=capa),
        E(lineas, color="#ced4da", ancho=5, cue=cue, capa=capa + 1),
        L([izq, der, np.array([(cx, cy - 230), (cx, cy + 230)])], cue=cue, capa=capa + 2),
    ]


def escenas():
    e1 = Escena(
        "Este invento que tienes en la oficina nació de un pegamento… que pegaba fatal.",
        nota(450, 1000, 320, cue="invento", rot=-6) + nota(640, 1080, 320, color="#ff8fab", cue="oficina", capa=3, rot=8) + [
            T("¡pegaba fatal!", (540, 1480), tam=110, color=ROJO, cue="fatal"),
        ],
    )

    matraz = curva([(500, 760), (500, 900), (380, 1200), (700, 1200), (580, 900), (580, 760)])[0]
    despega = {"tipo": "giro_a", "cue": "despegaba", "ang": -30, "dur": 0.6, "pivot": (700, 1380)}
    e2 = Escena(
        "En mil novecientos sesenta y ocho, el químico Spencer Silver quería crear un pegamento súper fuerte. Pero le "
        "salió uno flojísimo, que se despegaba sin dejar marca.",
        [
            S(np.vstack([matraz, matraz[:1]]), "#e9f5f9", alfa=180, cue="químico", capa=1),
            S(np.array([(430, 1080), (650, 1080), (700, 1195), (385, 1195)]), ("lineal", (0, 1080), (0, 1195),
                                                                               ["#bde0fe", "#4ea8de"]), cue="químico",
              capa=2),
            L([np.vstack([matraz, matraz[:1]])], cue="químico", capa=3),
            T("1968", (540, 520), tam=150, color=ROJO, cue="ocho"),
            T("Spencer Silver", (540, 650), tam=80, cue="Spencer"),
            *nota(820, 1300, 200, color="#ffffff", cue="flojísimo", anim=despega),
            T("¡flojísimo!", (300, 1450), tam=95, color=ROJO, cue="flojísimo"),
        ],
    )

    e3 = Escena(
        "Era un pegamento curioso: se pegaba y se despegaba una y otra vez. Pero durante años, nadie le encontró utilidad.",
        nota(540, 900, 260, color="#ffffff", cue="curioso") + reloj(540, 1300, 120, h=1, m=0, cue="años",
                                                                   anim_agujas={"tipo": "girar", "cue": "años", "vel": 300,
                                                                                "pivot": (540, 1300)}) + [
            T("se pega · se despega", (540, 560), tam=82, color=AZUL, cue="despegaba"),
            T("¿para qué sirve?", (540, 680), tam=82, color="#495057", cue="utilidad"),
        ],
    )

    caer = {"tipo": "mover", "cue": "cayeran", "dy": 420, "dur": 0.9}
    e4 = Escena(
        "Hasta que su compañero Art Fry, que cantaba en el coro de su iglesia, se hartó de que se le cayeran los "
        "marcapáginas del libro de canciones.",
        libro(540, 1050, cue="coro") + [
            *[x for (bx, rot) in [(420, -8), (650, 10)] for x in nota(bx, 760, 110, color="#ffffff", cue="marcapáginas",
                                                                      capa=6, rot=rot, anim=caer)],
            T("Art Fry", (540, 520), tam=100, cue="Art"),
            T("¡se caían!", (540, 1480), tam=100, color=ROJO, cue="cayeran"),
        ],
    )

    e5 = Escena(
        "Puso ese pegamento en los papelitos, y ya no se caían. Ni rompían las hojas.",
        libro(540, 1050, cue="papelitos") + nota(380, 800, 120, cue="papelitos", capa=6, rot=-5)
        + nota(700, 800, 120, cue="papelitos", capa=6, rot=6) + [
            check(540, 560, tam=1.3, cue="caían"),
            T("¡ni rompían las hojas!", (540, 1480), tam=88, color=VERDE, cue="rompían"),
        ],
    )

    pila = []
    it = Iso(540, 1050)
    for k in range(8):
        pila += it.caja(-160, -160, k * 14, 320, 320, 14, AMAR, capa=k * 2, cue="venta" if k == 0 else None,
                        colores=(luz(AMAR, 0.15), luz(AMAR, -0.05), luz(AMAR, -0.25)))
    e6 = Escena(
        "Salieron a la venta en mil novecientos ochenta. ¿Y el color amarillo? Dicen que fue casualidad: era el único "
        "papel que tenían a mano en el laboratorio de al lado.",
        pila + [
            T("1980", (540, 520), tam=150, color=ROJO, cue="ochenta"),
            T("¿amarillo? ¡casualidad!", (540, 1480), tam=82, color="#e09f3e", cue="casualidad"),
        ],
    )

    e7 = pregunta("¿Tú usas notas adhesivas? ¿Para qué? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
