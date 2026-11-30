"""La penicilina: el descuido que salvó millones de vidas."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, cilindro, disco, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "028-penicilina"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Se fue de VACACIONES… y descubrió la penicilina 🧫",
    "En 1928, Alexander Fleming volvió de vacaciones y encontró moho en una placa de bacterias: alrededor, las "
    "bacterias habían muerto. Así nació el primer antibiótico, que ha salvado millones de vidas. 💊\n\n"
    "¿Sabías que fue por un descuido? Te leo 👇",
    ["penicilina", "Fleming", "antibióticos", "inventos por accidente", "historia de la medicina"],
    "Se fue de VACACIONES… y descubrió la penicilina 🧫 👇",
)
AGAR, MOHO = "#f6e7b4", "#6a994e"


def placa(cx, cy, r=260, cue=None, capa=0, moho=False, halo=False, seed=1):
    rng = np.random.default_rng(seed)
    els = [sombra(cx + 10, cy + r * 0.45 + 30, r * 1.05, r * 0.16, cue=cue)]
    els += disco(cx, cy, r, r * 0.38, 26, "#e9f5f9", cue=cue, capa=capa)
    els.append(S(ell(cx, cy, r * 0.92, r * 0.34), ("radial", (cx - r * 0.2, cy - r * 0.1), r, ["#fff8dc", AGAR]),
                 cue=cue, capa=capa + 1))
    puntos = []
    for k in range(60):
        a, d = rng.uniform(0, 2 * math.pi), math.sqrt(rng.uniform(0, 1)) * 0.85
        x, y = cx + r * d * math.cos(a), cy + r * 0.32 * d * math.sin(a)
        if halo and math.hypot((x - (cx + r * 0.25)) / r, (y - cy) / (r * 0.34)) < 0.5:
            continue
        puntos.append(ell(x, y, 10, 5))
    els.append(S(puntos, "#e9c46a", cue=cue, capa=capa + 2))
    if moho:
        mx = cx + r * 0.25
        th = np.linspace(0, 2 * math.pi, 80)
        rr = r * 0.16 * (1 + 0.15 * np.sin(9 * th))
        forma = np.c_[mx + rr * np.cos(th), cy + rr * 0.4 * np.sin(th)]
        if halo:
            els.append(S(ell(mx, cy, r * 0.42, r * 0.15), "#fffdf0", cue=halo, capa=capa + 2))
        els.append(S(forma, ("radial", (mx, cy), r * 0.2, ["#d8f3dc", MOHO, "#386641"]), cue=moho, capa=capa + 3))
    els.append(S(ell(cx - r * 0.45, cy - r * 0.12, r * 0.25, r * 0.06, rot=-10), "#ffffff", alfa=130, cue=cue,
                 capa=capa + 4))
    return els


def escenas():
    e1 = Escena(
        "Un científico se fue de vacaciones, y dejó el laboratorio desordenado. Al volver, descubrió algo que ha salvado "
        "millones de vidas.",
        placa(540, 1050, 300, cue="laboratorio", moho="volver") + [
            T("¡de vacaciones!", (540, 560), tam=100, color=AZUL, cue="vacaciones"),
            T("millones de vidas", (540, 1450), tam=95, color=VERDE, cue="millones"),
        ],
    )

    e2 = Escena(
        "Era Alexander Fleming, en Londres, en mil novecientos veintiocho. Estudiaba bacterias en unas placas de cristal.",
        placa(330, 1000, 200, cue="placas", seed=2) + placa(760, 1150, 200, cue="placas", seed=3) + [
            T("1928", (540, 520), tam=150, color=ROJO, cue="veintiocho"),
            T("Alexander Fleming · Londres", (540, 660), tam=72, cue="Fleming"),
            T("bacterias", (540, 1450), tam=88, color="#e09f3e", cue="bacterias"),
        ],
    )

    e3 = Escena(
        "En una de las placas había crecido moho. Y alrededor del moho, las bacterias habían desaparecido.",
        placa(540, 1050, 330, cue="placas", moho="moho", halo="alrededor", seed=4) + [
            T("moho", (700, 800), tam=90, color=MOHO, cue="moho"),
            E(flecha((700, 850), (640, 1010), cabeza=24), color=MOHO, ancho=7, cue="moho", capa=10),
            T("¡sin bacterias!", (540, 1430), tam=100, color=ROJO, cue="desaparecido"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("alrededor", 600, 1050, 1.35)],
    )

    viales = []
    for k, x in enumerate((360, 540, 720)):
        viales += cilindro(x, 900, 50, 16, 260, "#e9f5f9", cue="penicilina", capa=k * 3)
        viales.append(S(rect(x - 44, 1000, 88, 160, r=10)[0], ("lineal", (x - 44, 0), (x + 44, 0), ["#fff3b0", "#ffd60a"]),
                        cue="penicilina", capa=k * 3 + 1, alfa=200))
        viales += cilindro(x, 870, 40, 13, 40, "#adb5bd", cue="penicilina", capa=k * 3 + 2)
    e4 = Escena(
        "Ese moho fabricaba una sustancia que mataba bacterias. La llamó penicilina: fue el primer antibiótico.",
        viales + [
            T("PENICILINA", (540, 560), tam=110, color=VERDE, cue="penicilina", fuente="Nunito-ExtraBold.ttf"),
            T("el primer antibiótico", (540, 1420), tam=88, color="#495057", cue="antibiótico"),
        ],
    )

    tanques = []
    for k, x in enumerate((300, 560, 820)):
        tanques += cilindro(x, 820, 110, 34, 420, "#ced4da", cue="cantidades", capa=k * 2)
    e5 = Escena(
        "En los años cuarenta se empezó a fabricar en grandes cantidades, y salvó a miles de heridos en la Segunda "
        "Guerra Mundial.",
        tanques + [
            T("años 40", (540, 560), tam=130, color=ROJO, cue="cuarenta"),
            T("¡miles de vidas!", (540, 1440), tam=100, color=VERDE, cue="salvó"),
        ],
    )

    medalla = ell(540, 1000, 170, 170)
    e6 = Escena(
        "En mil novecientos cuarenta y cinco recibió el premio Nobel. Y en su discurso avisó: si se abusa de ella, "
        "las bacterias se harán resistentes.",
        [
            S(np.array([(450, 640), (520, 640), (570, 860), (500, 860)]), "#3a86ff", cue="Nobel", capa=1),
            S(np.array([(630, 640), (560, 640), (510, 860), (580, 860)]), "#1d4ed8", cue="Nobel", capa=1),
            S(medalla, ("radial", (500, 950), 220, ["#fff3b0", "#ffc300", "#9c6f0a"]), cue="Nobel", capa=2),
            L([medalla, ell(540, 1000, 130, 130)], cue="Nobel", capa=3),
            T("1945", (540, 1010), tam=80, color="#7f5539", cue="cinco", fuente="Nunito-ExtraBold.ttf"),
            T("premio Nobel", (540, 520), tam=95, color="#e09f3e", cue="Nobel"),
            T("¡no abuses de ella!", (540, 1440), tam=88, color=ROJO, cue="abusa"),
        ],
    )

    e7 = pregunta("¿Sabías que el primer antibiótico se descubrió por un descuido? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
