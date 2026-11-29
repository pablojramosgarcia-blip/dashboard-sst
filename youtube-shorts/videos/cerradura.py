"""¿Por qué tu llave tiene esos dientes? Así funciona una cerradura."""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, flecha_curva, linea, rect
from volumen import L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cruz, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "010-cerradura"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Por qué tu llave tiene esos dientes? 🔑",
    "Dentro de la cerradura hay pernos partidos en dos que bloquean el cilindro. Solo la llave correcta los "
    "levanta a la altura exacta para que gire. La idea tiene unos 4.000 años: ya la usaban los egipcios. 🔐\n\n"
    "¿Cuántas llaves llevas encima? Te leo 👇",
    ["cerradura", "llave", "cómo funciona", "mecanismos", "historia"],
    "¿Por qué tu llave tiene esos dientes? 🔑 Te lo explico en 1 minuto 👇",
)
ORO, LATON, PERNO = "#e9c46a", "#d4a373", "#4ea8de"
XS = [270, 405, 540, 675, 810]
LARGOS = [70, 110, 50, 95, 80]
CORTE = 980


def llave(x0, y0, s=1.0, cue=None, capa=0, perfil=None, anim=None):
    """Llave de perfil. El borde superior de la hoja sigue el 'perfil' (lista de alturas)."""
    cabeza = ell(x0, y0, 110 * s, 95 * s)
    agujero = ell(x0 - 30 * s, y0, 26 * s, 26 * s)[::-1]
    hoja_top = [(x0 + 90 * s, y0 - 25 * s)]
    if perfil:
        for x, yb in perfil:
            hoja_top += [(x - 30, yb + 4), (x, yb), (x + 30, yb + 4)]
    else:
        for k in range(5):
            x = x0 + (160 + k * 70) * s
            hoja_top += [(x - 20 * s, y0 - 25 * s), (x, y0 - (55 + 18 * (k % 3)) * s), (x + 20 * s, y0 - 25 * s)]
    x_fin = hoja_top[-1][0] + 40
    hoja = np.array(hoja_top + [(x_fin, hoja_top[-1][1] + 10), (x_fin + 20, y0 + 10 * s), (x0 + 90 * s, y0 + 25 * s)])
    return [
        S(ell(x0 + 200 * s, y0 + 120 * s, 330 * s, 30 * s), "#000000", alfa=45, blur=16, cue=cue, capa=capa - 1),
        S([cabeza, agujero], ("radial", (x0 - 40 * s, y0 - 40 * s), 170 * s, ["#fff3b0", ORO, "#9c6f0a"]), cue=cue,
          capa=capa, anim=anim),
        S(hoja, ("lineal", (0, y0 - 70 * s), (0, y0 + 25 * s), ["#fff3b0", ORO, "#a07c1c"]), cue=cue, capa=capa,
          anim=anim),
        L([cabeza, agujero, hoja], cue=cue, capa=capa + 1, anim=anim),
    ]


def cuerpo(cue=None):
    carcasa = rect(150, 690, 780, CORTE - 690, r=20)[0]
    rotor = rect(150, CORTE, 780, 170, r=20)[0]
    els = [
        S(rect(160, 705, 780, 460, r=24)[0], "#000000", alfa=45, blur=22, capa=-2, cue=cue),
        S(carcasa, ("lineal", (0, 690), (0, CORTE), ["#ced4da", "#868e96"]), cue=cue, capa=0),
        S(rotor, ("lineal", (0, CORTE), (0, CORTE + 170), ["#ffe8a3", LATON, "#9c6644"]), cue=cue, capa=0),
    ]
    huecos = [rect(x - 24, 715, 48, CORTE + 150 - 715, r=10)[0] for x in XS]
    els.append(S(huecos, "#495057", alfa=200, cue=cue, capa=1))
    els.append(L([carcasa, rotor], cue=cue, capa=6))
    els.append(T("cilindro", (540, 1230), tam=72, color="#9c6644", cue=cue))
    return els


def pernos(tops, cue=None, capa=2):
    """Pernos: muelle + perno superior (azul) + perno inferior (dorado) con su parte de arriba en 'tops'."""
    els = []
    for x, top, largo in zip(XS, tops, LARGOS):
        sup = rect(x - 20, top - 110, 40, 110, r=10)[0]
        inf = np.array([(x - 20, top), (x + 20, top), (x + 20, top + largo - 12), (x, top + largo),
                        (x - 20, top + largo - 12)])
        muelle = [(x, 718)]
        n = 7
        for i in range(1, n + 1):
            y = 718 + (top - 110 - 718) * i / n
            muelle.append((x + (14 if i % 2 else -14), y))
        els += [
            S(sup, ("lineal", (x - 20, 0), (x + 20, 0), ["#a9d6f5", PERNO, "#1d4ed8"]), cue=cue, capa=capa),
            S(inf, ("lineal", (x - 20, 0), (x + 20, 0), ["#fff3b0", ORO, "#9c6f0a"]), cue=cue, capa=capa),
            L([sup, np.vstack([inf, inf[:1]])], cue=cue, capa=capa + 1),
            E([np.array(muelle)], color="#adb5bd", ancho=6, cue=cue, capa=capa, temb=0),
        ]
    return els


def linea_corte(color, cue=None, alfa=255):
    tr = [np.array([(x, CORTE), (x + 30, CORTE)]) for x in range(150, 930, 50)]
    return E(tr, color=color, ancho=8, cue=cue, capa=8, alfa=alfa)


def escenas():
    reposo = [CORTE + 150 - 20 - l for l in LARGOS]
    abierto = [CORTE for _ in LARGOS]
    erroneo = [CORTE, CORTE, CORTE + 28, CORTE, CORTE]
    perfil_ok = [(x, t + l) for x, t, l in zip(XS, abierto, LARGOS)]
    perfil_mal = [(x, t + l) for x, t, l in zip(XS, erroneo, LARGOS)]

    e1 = Escena(
        "¿Te has fijado en los dientes de tu llave? No están puestos al azar. Cada uno tiene una misión.",
        llave(230, 1050, 1.25) + [
            T("¿por qué", (540, 560), tam=120, color=ROJO, cue="dientes"),
            T("tiene dientes?", (540, 690), tam=110, color=ROJO, cue="dientes"),
            T("cada uno tiene una misión", (540, 1450), tam=70, color="#495057", cue="misión"),
        ],
    )

    e2 = Escena(
        "Dentro de la cerradura hay un cilindro que tiene que girar para abrir. Pero está bloqueado por unos "
        "pequeños pernos.",
        cuerpo() + pernos(reposo, cue="pernos") + [
            T("pernos", (540, 560), tam=95, color=AZUL, cue="pernos"),
        ],
    )

    e3 = Escena(
        "Cada perno está partido en dos, y un muelle lo empuja hacia abajo. Sin llave, cruzan la línea de corte, "
        "y el cilindro no puede girar.",
        cuerpo() + pernos(reposo) + [
            T("muelle", (950, 760), tam=62, color="#868e96", cue="muelle"),
            linea_corte(ROJO, cue="línea"),
            T("línea de corte", (540, 560), tam=90, color=ROJO, cue="línea"),
            cruz(540, 1360, tam=0.9, cue="girar"),
            T("¡bloqueado!", (540, 1480), tam=95, color=ROJO, cue="girar"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("partido", 470, 950, 1.35), ("línea", 540, 1000, 1.0)],
    )

    e4 = Escena(
        "Al meter la llave correcta, cada diente levanta su perno a la altura justa.",
        cuerpo() + pernos(abierto, cue="llave") + llave(-80, 1110, 1.0, cue="llave", capa=1, perfil=perfil_ok) + [
            T("llave correcta", (540, 560), tam=90, color=VERDE, cue="correcta"),
            E([np.array([(x, t + l + 60), (x, t + l + 10)]) for x, t, l in zip(XS, abierto, LARGOS)],
              color=VERDE, ancho=6, cue="levanta", capa=9),
        ],
    )

    e5 = Escena(
        "Todas las uniones quedan alineadas justo en la línea de corte. Y entonces, el cilindro gira.",
        cuerpo() + pernos(abierto) + llave(-80, 1110, 1.0, capa=1, perfil=perfil_ok) + [
            linea_corte(VERDE, cue="alineadas"),
            check(540, 560, tam=1.2, cue="alineadas"),
            E(flecha_curva([(400, 1330), (540, 1400), (680, 1330)], cabeza=30), color=VERDE, ancho=9, cue="gira",
              capa=9),
            T("¡gira!", (540, 1500), tam=110, color=VERDE, cue="gira"),
        ],
    )

    e6 = Escena(
        "Con una llave equivocada, aunque sea por un milímetro, algún perno se queda en medio, y nada se mueve.",
        cuerpo() + pernos(erroneo, cue="equivocada") + llave(-80, 1110, 1.0, cue="equivocada", capa=1,
                                                             perfil=perfil_mal) + [
            linea_corte(ROJO, cue="milímetro"),
            S(rect(500, 860, 80, 200, r=30)[0], ROJO, alfa=90, blur=24, capa=-1, cue="medio"),
            cruz(540, 560, tam=1.0, cue="mueve"),
            T("un solo milímetro", (540, 1480), tam=85, color=ROJO, cue="milímetro"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("medio", 540, 980, 1.4)],
    )

    madera = rect(200, 1080, 680, 160, r=14)[0]
    e7 = Escena(
        "Linus Yale perfeccionó este sistema hacia mil ochocientos sesenta. Pero la idea es mucho más antigua: "
        "los egipcios ya usaban cerraduras de madera con pernos hace unos cuatro mil años.",
        [
            T("Linus Yale", (540, 560), tam=95, cue="Linus"),
            T("1860", (540, 690), tam=130, color=ROJO, cue="sesenta"),
            S(rect(212, 1095, 680, 160, r=14)[0], "#000000", alfa=45, blur=16, capa=0, cue="egipcios"),
            S(madera, ("lineal", (0, 1080), (0, 1240), ["#ddb892", "#b08968", "#7f5539"]), capa=1, cue="egipcios"),
            E([np.array([(220, y), (860, y + 6)]) for y in (1110, 1150, 1195)], color="#9c6644", ancho=4,
              cue="egipcios", capa=2, alfa=150),
            S([rect(x - 18, 1000, 36, 120, r=8)[0] for x in (360, 460, 560, 660)],
              ("lineal", (0, 1000), (0, 1120), ["#ddb892", "#7f5539"]), capa=3, cue="pernos"),
            L([madera] + [rect(x - 18, 1000, 36, 120, r=8)[0] for x in (360, 460, 560, 660)], capa=4,
              cue="egipcios"),
            T("¡hace 4.000 años!", (540, 1400), tam=100, color=ROJO, cue="cuatro"),
        ],
    )

    e8 = pregunta("¿Cuántas llaves llevas tú encima ahora mismo? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
