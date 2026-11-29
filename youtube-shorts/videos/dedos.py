"""¿Por qué se arrugan los dedos en el agua?"""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, PIEL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "020-dedos-arrugados"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué se ARRUGAN los dedos en el agua? 🖐️💧",
    "No es porque absorban agua: lo provocan tus nervios, que estrechan los vasos sanguíneos de las yemas. "
    "Y un experimento de 2013 vio que con los dedos arrugados agarramos mejor las cosas mojadas. 🛞\n\n"
    "¿Te habías fijado? Te leo 👇",
    ["dedos arrugados", "cuerpo humano", "piel", "ciencia", "curiosidades"],
    "¿Por qué se ARRUGAN los dedos en el agua? 🖐️💧 No es lo que piensas 👇",
)


def mano(cx, cy, s=1.0, cue=None, arrugas=False, capa=0, color=PIEL, liso=None):
    k = s
    els = [S(ell(cx + 20, cy + 330 * k, 230 * k, 40 * k), "#000000", alfa=40, blur=18, cue=cue, capa=capa - 1)]
    dedos = []
    for i, (dx, largo) in enumerate([(-135, 300), (-45, 350), (45, 330), (135, 270)]):
        dedos.append(rect(cx + dx * k - 40 * k, cy - (largo + 40) * k, 80 * k, (largo + 120) * k, r=40 * k)[0])
    pulgar = curva([(cx - 190 * k, cy + 110 * k), (cx - 290 * k, cy - 10 * k), (cx - 300 * k, cy - 90 * k),
                    (cx - 250 * k, cy - 110 * k), (cx - 200 * k, cy - 40 * k), (cx - 150 * k, cy + 20 * k)])[0]
    palma = rect(cx - 190 * k, cy - 40 * k, 380 * k, 330 * k, r=90 * k)[0]
    grad = ("lineal", (cx - 300 * k, 0), (cx + 200 * k, 0), [luz(color, 0.25), color, luz(color, -0.25)])
    els += [S(dedos + [pulgar], grad, cue=cue, capa=capa), L(dedos + [pulgar], cue=cue, capa=capa),
            S(palma, grad, cue=cue, capa=capa + 1), L([palma], cue=cue, capa=capa + 1)]
    if arrugas:
        tr = []
        for i, (dx, largo) in enumerate([(-135, 300), (-45, 350), (45, 330), (135, 270)]):
            if i == liso:
                continue
            top = cy - (largo + 40) * k
            for j in range(4):
                y = top + (30 + j * 22) * k
                tr += curva([(cx + dx * k - 26 * k, y), (cx + dx * k - 8 * k, y - 8 * k), (cx + dx * k + 10 * k, y + 6 * k),
                             (cx + dx * k + 26 * k, y - 4 * k)], n=6)
        els.append(E(tr, color=luz(color, -0.45), ancho=4, cue=arrugas, capa=capa + 2))
    return els


def corte_yema(cx, cy, estrecho=False, cue=None):
    piel = rect(cx - 380, cy - 220, 760, 440, r=200)[0]
    dermis = rect(cx - 330, cy - 170, 660, 340, r=160)[0]
    ancho = 14 if estrecho else 34
    vasos = [curva([(cx - 300, cy + y), (cx - 100, cy + y - 30), (cx + 100, cy + y + 20), (cx + 300, cy + y)])[0]
             for y in (-60, 20, 90)]
    return [
        S(piel, ("lineal", (0, cy - 220), (0, cy + 220), ["#ffd8be", "#f1c27d"]), cue=cue, capa=1),
        S(dermis, ("lineal", (0, cy - 170), (0, cy + 170), ["#ffb4a2", "#e5989b"]), cue=cue, capa=2),
        E(vasos, color="#c1121f", ancho=ancho, cue=cue, capa=3, temb=0),
        E([v + np.array([0, -ancho * 0.25]) for v in vasos], color="#ff6b6b", ancho=ancho * 0.35, cue=cue, capa=4,
          temb=0, sonido=False),
        L([piel, dermis], cue=cue, capa=5),
    ]


def escenas():
    e1 = Escena(
        "¿Por qué se te arrugan los dedos en el agua? No es porque absorban agua: es tu cuerpo haciéndolo a "
        "propósito.",
        mano(540, 1100, 1.0, arrugas="arrugan") + [
            T("¿por qué se arrugan?", (540, 520), tam=95, color=AZUL, cue="arrugan"),
            T("¡a propósito!", (540, 1530), tam=100, color=ROJO, cue="propósito"),
        ],
    )

    e2 = Escena(
        "Si fuera solo por el agua, se arrugaría toda la piel. Pero solo pasa en los dedos de las manos y de los pies.",
        mano(540, 1100, 1.0, arrugas="dedos") + [
            S(rect(0, 1020, 1080, 700)[0], ("lineal", (0, 1020), (0, 1700), ["#90e0ef", "#0077b6"]), alfa=110,
              capa=10, cue="agua"),
            T("solo en los dedos", (540, 520), tam=95, color=AZUL, cue="dedos"),
            S(ell(540, 750, 260, 80), "#ffd60a", alfa=90, blur=30, capa=9, cue="solo"),
        ],
    )

    e3 = Escena(
        "En realidad, lo provocan tus nervios. Tras unos minutos en el agua, los vasos sanguíneos de las yemas "
        "se estrechan.",
        corte_yema(540, 1000, estrecho=False, cue="nervios") + [
            E([np.array([(150, 1340), (300, 1250), (420, 1300), (560, 1210)])], color="#ffd60a", ancho=9,
              cue="nervios", capa=8),
            T("nervios", (240, 1420), tam=78, color="#e09f3e", cue="nervios"),
            T("vasos sanguíneos", (540, 600), tam=88, color="#c1121f", cue="vasos"),
            T("se estrechan", (540, 1500), tam=95, color=ROJO, cue="estrechan"),
        ],
    )

    e4 = Escena(
        "La yema pierde un poco de volumen, y la piel, que está bien sujeta por debajo, se arruga hacia dentro.",
        corte_yema(540, 1000, estrecho=True, cue="yema") + [
            E([np.array([(x, 780), (x, 830)]) for x in range(250, 860, 70)], color="#9c6644", ancho=6, cue="sujeta",
              capa=8),
            E(flecha((540, 680), (540, 770), cabeza=26) + flecha((330, 700), (360, 790), cabeza=26)
              + flecha((750, 700), (720, 790), cabeza=26), color=ROJO, ancho=8, cue="arruga", capa=9),
            T("¡se arruga!", (540, 1450), tam=110, color=ROJO, cue="arruga"),
        ],
    )

    e5 = Escena(
        "De hecho, los médicos saben que si los nervios de un dedo están dañados, ese dedo no se arruga.",
        mano(540, 1100, 1.0, arrugas="médicos", liso=0) + [
            cruz(405, 690, tam=0.5, cue="dañados"),
            T("nervio dañado = sin arrugas", (540, 500), tam=72, color=ROJO, cue="dañados"),
        ],
    )

    neum = []
    for k in range(7):
        neum.append(np.array([(700 + k * 40, 760), (730 + k * 40, 800), (700 + k * 40, 840)]))
    e6 = Escena(
        "¿Y para qué sirve? Un experimento de dos mil trece vio que, con los dedos arrugados, agarramos mejor las "
        "cosas mojadas. Como el dibujo de un neumático.",
        mano(330, 1200, 0.7, arrugas="experimento") + [
            S(ell(840, 800, 190, 190), ("radial", (800, 760), 210, ["#495057", "#111111"]), cue="neumático", capa=1),
            S(ell(840, 800, 90, 90), ("radial", (820, 780), 100, ["#dee2e6", "#6c757d"]), cue="neumático", capa=2),
            E(neum, color="#6c757d", ancho=7, cue="neumático", capa=3),
            T("2013", (540, 500), tam=130, color=ROJO, cue="trece"),
            T("¡mejor agarre!", (540, 1530), tam=100, color=VERDE, cue="agarramos"),
            *[x for p in [(700, 1250), (790, 1300), (870, 1240)] for x in esfera(p[0], p[1], 34, "#4ea8de",
                                                                                cue="mojadas", capa=5)],
        ],
    )

    e7 = pregunta("¿Te habías fijado en que solo se arrugan los dedos? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
