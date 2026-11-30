"""¿Por qué bostezamos? Y por qué se contagia."""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, PIEL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta,
                          termometro)
from videos.velcro import perro

REALISTA = True
SLUG = "021-bostezo"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué BOSTEZAMOS? 🥱 (y por qué se contagia)",
    "No es por falta de oxígeno: los experimentos lo descartaron. Una de las teorías con más apoyo dice que "
    "bostezar ayuda a enfriar el cerebro. Y se contagia más con la gente que queremos… ¡hasta a los perros! 🐶\n\n"
    "¿Cuántas veces has bostezado con este vídeo? Te leo 👇",
    ["bostezo", "bostezar", "cuerpo humano", "cerebro", "curiosidades"],
    "¿Por qué BOSTEZAMOS? 🥱 Seguro que bostezas antes de que acabe 👇",
)


def cara(cx, cy, r=170, bostezo=True, cue=None, capa=0, pelo="#6c584c"):
    els = [sombra(cx, cy + r * 1.25, r * 0.9, r * 0.16, cue=cue)]
    els += esfera(cx, cy, r, PIEL, cue=cue, capa=capa)
    els.append(S(np.vstack([arco(cx, cy - r * 0.05, r * 1.02, 195, 345)[0]]), pelo, cue=cue, capa=capa + 1))
    if bostezo:
        ojos = arco(cx - r * 0.38, cy - r * 0.1, r * 0.16, 200, 340) + arco(cx + r * 0.38, cy - r * 0.1, r * 0.16,
                                                                            200, 340)
        boca = ell(cx, cy + r * 0.45, r * 0.26, r * 0.36)
        els += [
            S(boca, ("radial", (cx, cy + r * 0.5), r * 0.4, ["#9d0208", "#370617"]), cue=cue, capa=capa + 2),
            S(ell(cx, cy + r * 0.66, r * 0.16, r * 0.1), "#ff8fa3", cue=cue, capa=capa + 3),
            L([boca] + ojos, cue=cue, capa=capa + 4, ancho=7),
            S(ell(cx - r * 0.6, cy + r * 0.05, r * 0.05, r * 0.08), "#90e0ef", cue=cue, capa=capa + 4),
        ]
    else:
        els += [
            *esfera(cx - r * 0.38, cy - r * 0.1, r * 0.08, "#212529", cue=cue, capa=capa + 2, borde=False),
            *esfera(cx + r * 0.38, cy - r * 0.1, r * 0.08, "#212529", cue=cue, capa=capa + 2, borde=False),
            L(arco(cx, cy + r * 0.3, r * 0.3, 30, 150), cue=cue, capa=capa + 3, ancho=7),
        ]
    return els


def cerebro(cx, cy, s=1.0, cue=None, capa=0, color="#ffafcc"):
    k = s
    forma = curva([(cx - 200 * k, cy + 60 * k), (cx - 230 * k, cy - 60 * k), (cx - 150 * k, cy - 160 * k),
                   (cx, cy - 190 * k), (cx + 150 * k, cy - 170 * k), (cx + 230 * k, cy - 70 * k),
                   (cx + 210 * k, cy + 70 * k), (cx + 100 * k, cy + 130 * k), (cx - 100 * k, cy + 130 * k),
                   (cx - 200 * k, cy + 60 * k)])[0]
    surcos = (curva([(cx - 150 * k, cy - 80 * k), (cx - 80 * k, cy - 120 * k), (cx - 20 * k, cy - 60 * k)])
              + curva([(cx + 20 * k, cy - 140 * k), (cx + 60 * k, cy - 60 * k), (cx + 150 * k, cy - 90 * k)])
              + curva([(cx - 160 * k, cy + 20 * k), (cx - 60 * k, cy + 10 * k), (cx + 40 * k, cy + 60 * k)])
              + curva([(cx + 80 * k, cy - 10 * k), (cx + 170 * k, cy + 30 * k)]))
    return [
        S(forma, ("radial", (cx - 60 * k, cy - 90 * k), 280 * k, [luz(color, 0.4), color, luz(color, -0.3)]), cue=cue,
          capa=capa),
        L([forma], cue=cue, capa=capa + 1),
        E(surcos, color=luz(color, -0.45), ancho=6, cue=cue, capa=capa + 2),
    ]


def escenas():
    e1 = Escena(
        "Seguro que bostezas antes de que termine este vídeo. Pero, ¿sabes por qué bostezamos?",
        cara(540, 1000, 200, bostezo=True, cue="bostezas") + [
            T("¿por qué bostezamos?", (540, 520), tam=95, color=AZUL, cue="bostezamos"),
        ],
    )

    botella = rect(320, 780, 160, 480, r=60)[0]
    e2 = Escena(
        "Durante años se pensó que era por falta de oxígeno. Pero en los experimentos, respirando más oxígeno, "
        "la gente seguía bostezando igual.",
        [
            S(botella, ("lineal", (320, 0), (480, 0), ["#90e0ef", "#0096c7", "#023e8a"]), cue="oxígeno", capa=1),
            S(rect(360, 720, 80, 70, r=10)[0], "#adb5bd", cue="oxígeno", capa=2),
            L([botella], cue="oxígeno", capa=3),
            T("O2", (400, 1020), tam=110, color="#ffffff", cue="oxígeno", fuente="Nunito-ExtraBold.ttf"),
            *cara(760, 1000, 150, bostezo=True, cue="experimentos"),
            cruz(400, 650, tam=0.7, cue="igual"),
            T("¿falta de oxígeno?", (540, 470), tam=88, color=ROJO, cue="falta"),
        ],
    )

    e3 = Escena(
        "Hoy, una de las teorías con más apoyo es otra: bostezar ayudaría a enfriar el cerebro.",
        cerebro(450, 1000, 1.3, cue="teorías") + termometro(880, 760, 460, 0.35, cue="enfriar", color=AZUL) + [
            E(flecha((120, 760), (260, 860), cabeza=26) + flecha((120, 1250), (260, 1150), cabeza=26), color=AZUL,
              ancho=9, cue="enfriar", capa=10),
            T("¡enfriar el cerebro!", (540, 520), tam=90, color=AZUL, cue="enfriar"),
        ],
    )

    perfil = curva([(560, 640), (440, 650), (380, 760), (360, 880), (330, 940), (360, 970), (360, 1030),
                    (390, 1080), (390, 1180), (470, 1240), (600, 1240), (700, 1150), (720, 900), (680, 720),
                    (560, 640)])[0]
    e4 = Escena(
        "Al abrir mucho la boca, entra una gran bocanada de aire, y al estirar la mandíbula, se mueve más sangre "
        "por la cabeza.",
        [
            S(perfil, ("lineal", (330, 0), (720, 0), [luz(PIEL, 0.3), PIEL, luz(PIEL, -0.3)]), cue="boca", capa=1),
            S(ell(400, 1060, 40, 60), "#370617", cue="boca", capa=2),
            L([perfil], cue="boca", capa=3),
            E(flecha((120, 1060), (360, 1060), cabeza=30), color=AZUL, ancho=12, cue="aire", capa=6),
            T("aire", (200, 980), tam=78, color=AZUL, cue="aire"),
            E(curva([(600, 1200), (660, 1000), (620, 820), (540, 720)]), color=ROJO, ancho=10, cue="sangre", capa=6),
            T("más sangre", (840, 900), tam=78, color=ROJO, cue="sangre"),
        ],
    )

    e5 = Escena(
        "Y se contagia: basta con ver, oír, o incluso leer sobre un bostezo. Y pasa más con la gente a la que "
        "queremos.",
        cara(300, 1000, 140, bostezo=True, cue="contagia") + cara(780, 1000, 140, bostezo=True, cue="ver") + [
            E(flecha((470, 1000), (610, 1000), cabeza=28), color="#9b5de5", ancho=10, cue="contagia", capa=10),
            T("¡se contagia!", (540, 520), tam=110, color="#9b5de5", cue="contagia"),
            S(curva([(540, 1460), (470, 1390), (480, 1330), (540, 1350), (600, 1330), (610, 1390), (540, 1460)])[0],
              ROJO, cue="queremos", capa=5),
            T("más con quien queremos", (540, 1560), tam=70, color=ROJO, cue="queremos"),
        ],
    )

    utero = ell(780, 1180, 190, 190)
    e6 = Escena(
        "Hasta los perros pueden contagiarse de nuestros bostezos. Y los bebés ya bostezan antes de nacer.",
        perro(320, 1300, 0.9, cue="perros") + [
            S(ell(463, 1052, 18, 22), "#370617", cue="perros", capa=8),
            T("¡los perros!", (320, 560), tam=88, color="#b07d4f", cue="perros"),
            S(utero, ("radial", (760, 1150), 220, ["#ffe5ec", "#ffc2d1", "#ff8fab"]), cue="bebés", capa=1),
            L([utero], cue="bebés", capa=2),
            *esfera(760, 1120, 60, PIEL, cue="bebés", capa=3),
            S(ell(810, 1220, 90, 70), PIEL, cue="bebés", capa=3),
            T("antes de nacer", (780, 1440), tam=72, color="#ff5d8f", cue="nacer"),
        ],
    )

    e7 = pregunta("¿Cuántas veces has bostezado viendo este vídeo? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
