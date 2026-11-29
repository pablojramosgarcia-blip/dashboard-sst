"""¿Por qué nos da hipo?"""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import L, S, cilindro, esfera, luz, sombra
from videos.comun import (AZUL, PIEL, ROJO, VELOCIDAD, VERDE, VOZ, cruz, cta, ell, metadatos, pregunta, reloj,
                          termometro)

REALISTA = True
SLUG = "022-hipo"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué nos da HIPO? 😮 (récord: 68 años)",
    "El diafragma se contrae de golpe, tomas aire de repente y las cuerdas vocales se cierran: ¡hip! Comer rápido "
    "o el gas lo provocan. Y un hombre tuvo hipo durante 68 años seguidos. 😮\n\n"
    "¿Cuál es tu truco para quitarlo? Te leo 👇",
    ["hipo", "diafragma", "cuerpo humano", "salud", "curiosidades"],
    "¿Por qué nos da HIPO? 😮 Un hombre lo tuvo 68 años 👇",
)
PULMON, DIAF = "#ff8fab", "#c1121f"


def torso(cx, cy, cue=None, diaf_anim=None):
    cuerpo = curva([(cx - 260, cy + 420), (cx - 290, cy), (cx - 230, cy - 300), (cx - 90, cy - 380),
                    (cx + 90, cy - 380), (cx + 230, cy - 300), (cx + 290, cy), (cx + 260, cy + 420)])[0]
    pul_i = curva([(cx - 30, cy - 260), (cx - 120, cy - 250), (cx - 210, cy - 100), (cx - 220, cy + 90),
                   (cx - 120, cy + 120), (cx - 40, cy + 80), (cx - 30, cy - 260)])[0]
    pul_d = pul_i * np.array([-1, 1]) + np.array([2 * cx, 0])
    diaf = curva([(cx - 250, cy + 170), (cx - 150, cy + 90), (cx, cy + 60), (cx + 150, cy + 90), (cx + 250, cy + 170)])
    return [
        S(cuerpo, ("lineal", (cx - 290, 0), (cx + 290, 0), [luz(PIEL, 0.25), PIEL, luz(PIEL, -0.25)]), cue=cue,
          capa=0),
        L([cuerpo], cue=cue, capa=1),
        *cilindro(cx, cy - 420, 22, 8, 180, "#ffc2d1", cue=cue, capa=2, borde=False),
        S([pul_i, pul_d], ("radial", (cx - 80, cy - 120), 300, ["#ffe5ec", PULMON, "#c9184a"]), cue=cue, capa=3),
        L([pul_i, pul_d], cue=cue, capa=4),
        E(diaf, color=DIAF, ancho=28, cue=cue, capa=5, temb=0, anim=diaf_anim),
        E([d + np.array([0, -8]) for d in diaf], color="#ff6b6b", ancho=8, cue=cue, capa=6, temb=0, sonido=False,
          anim=diaf_anim),
    ]


def escenas():
    e1 = Escena(
        "¿Por qué nos da hipo? Es un pequeño error de tu cuerpo. Y tiene hasta récord mundial.",
        torso(540, 1060) + [
            T("¡HIP!", (540, 520), tam=170, color=ROJO, cue="hipo"),
            T("récord mundial", (540, 1560), tam=82, color="#e09f3e", cue="récord"),
        ],
    )

    e2 = Escena(
        "Bajo los pulmones hay un músculo con forma de cúpula: el diafragma. Es el que te ayuda a respirar.",
        torso(540, 1060, cue="pulmones") + [
            T("pulmones", (540, 520), tam=95, color="#c9184a", cue="pulmones"),
            T("diafragma", (540, 1400), tam=95, color=DIAF, cue="diafragma"),
            E(flecha((540, 1340), (540, 1150), cabeza=26), color=DIAF, ancho=7, cue="diafragma", capa=10),
        ],
    )

    salto = {"tipo": "mover", "cue": "golpe", "dy": 60, "dur": 0.35, "rebote": True}
    e3 = Escena(
        "Con el hipo, el diafragma se contrae de golpe, sin avisar, y tomas aire de repente.",
        torso(540, 1060, diaf_anim=salto) + [
            E(flecha((540, 520), (540, 640), cabeza=30), color=AZUL, ancho=12, cue="aire", capa=10),
            T("¡de golpe!", (540, 1450), tam=110, color=ROJO, cue="golpe"),
            T("aire", (700, 560), tam=80, color=AZUL, cue="aire"),
        ],
    )

    cierra_i = {"tipo": "giro_a", "cue": "cierran", "ang": 28, "dur": 0.25, "pivot": (330, 1000)}
    cierra_d = {"tipo": "giro_a", "cue": "cierran", "ang": -28, "dur": 0.25, "pivot": (750, 1000)}
    garganta = rect(240, 700, 600, 600, r=280)[0]
    e4 = Escena(
        "Justo después, las cuerdas vocales se cierran de golpe. Ese portazo es el ruidito: ¡hip!",
        [
            S(garganta, ("radial", (540, 1000), 320, ["#ffccd5", "#ff8fa3", "#c9184a"]), cue="cuerdas", capa=0),
            L([garganta], cue="cuerdas", capa=1),
            S(ell(540, 1000, 200, 60), "#370617", cue="cuerdas", capa=2),
            S(np.array([(330, 940), (530, 990), (530, 1010), (330, 1060)]), "#fff0f3", cue="cuerdas", capa=3,
              anim=cierra_i),
            S(np.array([(750, 940), (550, 990), (550, 1010), (750, 1060)]), "#fff0f3", cue="cuerdas", capa=3,
              anim=cierra_d),
            T("cuerdas vocales", (540, 560), tam=88, color="#c9184a", cue="cuerdas"),
            T("¡HIP!", (540, 1450), tam=170, color=ROJO, cue="hip"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("cierran", 540, 1000, 1.2)],
    )

    botella = rect(470, 860, 140, 380, r=50)[0]
    burbujas = [ell(500 + dx, 1100 + dy, 9, 9) for dx, dy in [(10, 0), (60, -70), (30, -140), (80, -200), (40, 60)]]
    e5 = Escena(
        "Suele empezar por comer muy rápido, beber refrescos con gas, o un cambio brusco de temperatura.",
        reloj(220, 1000, 120, h=3, m=0, cue="rápido",
              anim_agujas={"tipo": "girar", "cue": "rápido", "vel": 200, "pivot": (220, 1000)}) + [
            T("comer rápido", (220, 1210), tam=60, color="#495057", cue="rápido"),
            S(botella, ("lineal", (470, 0), (610, 0), ["#95d5b2", "#2d6a4f", "#1b4332"]), cue="gas", capa=1, alfa=230),
            S(rect(505, 800, 70, 70, r=10)[0], "#e63946", cue="gas", capa=2),
            L([botella] + burbujas, cue="gas", capa=3),
            T("con gas", (540, 1300), tam=60, color="#495057", cue="gas"),
            *termometro(860, 820, 360, 0.7, cue="temperatura", capa=1),
            T("cambio de", (860, 1320), tam=56, color="#495057", cue="temperatura"),
            T("temperatura", (860, 1380), tam=56, color="#495057", cue="temperatura"),
        ],
    )

    vaso = np.array([(380, 820), (700, 820), (660, 1300), (420, 1300)])
    e6 = Escena(
        "Los remedios caseros, como aguantar la respiración o beber agua fría, a veces funcionan. Aunque la ciencia "
        "todavía no está segura de por qué.",
        [
            S(vaso + np.array([16, 24]), "#000000", alfa=40, blur=16, capa=-1, cue="agua"),
            S(np.array([(395, 950), (685, 950), (660, 1300), (420, 1300)]), ("lineal", (0, 950), (0, 1300),
                                                                              ["#caf0f8", "#48cae4"]), cue="agua",
              capa=1, alfa=210),
            S(vaso, "#ffffff", alfa=60, cue="agua", capa=2),
            L([np.vstack([vaso, vaso[:1]])], cue="agua", capa=3),
            *[x for c in [(480, 1020), (590, 1090), (520, 1180)] for x in
              esfera(c[0], c[1], 26, "#e0fbfc", cue="fría", capa=4)],
            T("¿funciona?", (540, 560), tam=110, color=AZUL, cue="funcionan"),
            T("¿por qué? ni idea…", (540, 1460), tam=82, color="#495057", cue="segura"),
        ],
    )

    calendario = rect(320, 760, 440, 440, r=30)[0]
    e7 = Escena(
        "El récord lo tiene un hombre que tuvo hipo durante sesenta y ocho años seguidos.",
        [
            S(calendario + np.array([14, 22]), "#000000", alfa=40, blur=16, capa=-1, cue="récord"),
            S(calendario, "#ffffff", cue="récord", capa=1),
            S(rect(320, 760, 440, 120, r=30)[0], ROJO, cue="récord", capa=2),
            L([calendario], cue="récord", capa=3),
            T("68", (540, 1060), tam=200, color="#212529", cue="sesenta", fuente="Nunito-ExtraBold.ttf"),
            T("años", (540, 1170), tam=70, color="#495057", cue="años"),
            T("¡con hipo!", (540, 1450), tam=110, color=ROJO, cue="seguidos"),
        ],
    )

    e8 = pregunta("¿Cuál es tu truco para quitar el hipo? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
