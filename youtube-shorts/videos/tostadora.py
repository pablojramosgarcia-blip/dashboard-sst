"""¿Cómo sabe la tostadora cuándo saltar?"""
import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, cilindro, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, calor, cta, ell, metadatos, pregunta, reloj)

REALISTA = True
SLUG = "011-tostadora"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "¿Cómo sabe la tostadora cuándo SALTAR? 🍞",
    "Unos hilos que se ponen al rojo vivo, la reacción de Maillard que dora el pan, un temporizador y un "
    "muelle. Y todo empezó con un inventor harto de las tostadas quemadas en 1919. 🍞\n\n"
    "¿Doradita o casi quemada? Te leo 👇",
    ["tostadora", "pan", "reacción de Maillard", "cocina", "cómo funciona"],
    "¿Cómo sabe la tostadora cuándo SALTAR? 🍞 Dentro hay un muelle, un imán y un reloj 👇",
)
PAN, CORTEZA, DORADO = "#f3d9a4", "#b5651d", "#d4a017"


def rebanada(x, y, w=170, h=200, color=PAN):
    """Forma de rebanada de pan (vista de frente) con la base en y."""
    top = curva([(x - w / 2, y - h * 0.72), (x - w * 0.55, y - h * 0.92), (x - w * 0.25, y - h),
                 (x, y - h * 0.93), (x + w * 0.25, y - h), (x + w * 0.55, y - h * 0.92),
                 (x + w / 2, y - h * 0.72)])[0]
    return np.vstack([[(x - w / 2, y)], top, [(x + w / 2, y)]])


def pan(x, y, w=170, h=200, cue=None, capa=0, anim=None, tostado=0.0):
    forma = rebanada(x, y, w, h)
    miga = rebanada(x, y - 10, w - 26, h - 26)
    c_miga = PAN if tostado < 0.5 else "#e0a458"
    return [
        S(forma, ("lineal", (0, y - h), (0, y), [luz(CORTEZA, 0.15), CORTEZA]), cue=cue, capa=capa, anim=anim),
        S(miga, ("radial", (x, y - h * 0.5), w * 0.8, ["#fff3d6", c_miga, luz(c_miga, -0.1)]), cue=cue, capa=capa,
          anim=anim),
        L([forma], cue=cue, capa=capa + 1, anim=anim),
    ]


def tostadora(cx, cy, cue=None, salto=None):
    w, d, h = 380, 220, 240
    it = Iso(cx - (w - d) / 2 * 0.866, cy - ((w + d) * 0.25 - h) + 60)
    top = it.arriba(0, 0, 0, w, d, h)
    fr = it.frente(0, 0, 0, w, d, h)
    ranuras = [top(rect(50, 70 + k * 70, 280, 30, r=12))[0] for k in range(2)]
    els = [S(it.pts([(-30, -20, 0), (w + 30, -20, 0), (w + 30, d + 40, 0), (-30, d + 40, 0)]), "#000000",
             alfa=55, blur=24, capa=-5, cue=cue)]
    els += it.caja(0, 0, 0, w, d, h, "#ced4da", cue=cue, capa=3, colores=("#f1f3f5", "#dee2e6", "#868e96"))
    els.append(S(ranuras, "#212529", cue=cue, capa=4))
    # panes asomando por las ranuras
    for k in range(2):
        f = it.plano((50, 85 + k * 70, h), (1, 0, 0), (0, 0, -1))
        forma = f([rebanada(140, 0, 210, 150)])[0]
        els.append(S(forma, ("lineal", tuple(forma[0]), tuple(forma[len(forma) // 2]), ["#e0a458", CORTEZA]),
                     cue=cue, capa=5 + k, anim=salto))
        els.append(L([forma], cue=cue, capa=5 + k, anim=salto))
    pal = fr(rect(330, 40, 30, 60, r=10))[0]
    els.append(S(pal, "#212529", cue=cue, capa=5))
    perilla = fr(circulo(60, 170, 26))[0]
    els.append(S(perilla, ("radial", tuple(perilla.mean(axis=0)), 30, ["#ffffff", "#495057"]), cue=cue, capa=5))
    return els


def corte(cue=None, rojo=False):
    caja = rect(170, 720, 720, 600, r=40)[0]
    els = [
        S(rect(185, 740, 720, 600, r=40)[0], "#000000", alfa=45, blur=22, capa=-3, cue=cue),
        S(caja, ("lineal", (170, 0), (890, 0), ["#f1f3f5", "#ced4da", "#868e96"]), cue=cue, capa=0),
        S(rect(200, 750, 660, 540, r=24)[0], ("lineal", (0, 750), (0, 1290), ["#495057", "#212529"]), cue=cue,
          capa=1),
        L([caja], cue=cue, capa=2),
    ]
    for x in (270, 470, 650, 830):
        if x > 800:
            continue
        hilo = [(x, 780)]
        for i in range(1, 13):
            hilo.append((x + (14 if i % 2 else -14), 780 + i * 38))
        col = "#ff6b35" if rojo else "#868e96"
        els.append(E([np.array(hilo)], color=col, ancho=7, cue=cue, capa=3, temb=0))
        if rojo:
            els.append(S(rect(x - 30, 780, 60, 460, r=30)[0], "#ff4d00", alfa=110, blur=22, cue=cue, capa=2))
    els += pan(370, 1210, 150, 380, cue=cue, capa=4)
    els += pan(560, 1210, 150, 380, cue=cue, capa=4)
    els.append(S(rect(230, 1215, 600, 26, r=10)[0], "#adb5bd", cue=cue, capa=6))
    els.append(S(rect(860, 1150, 120, 40, r=16)[0], "#212529", cue=cue, capa=6))
    return els


def escenas():
    salto = {"tipo": "mover", "cue": "saltar", "dy": -140, "dur": 0.45, "rebote": True}
    e1 = Escena(
        "¿Cómo sabe la tostadora cuándo tiene que saltar? Dentro esconde un muelle, un imán, y un pequeño reloj.",
        tostadora(540, 1000, salto=salto) + [
            T("¡POP!", (820, 560), tam=150, color=ROJO, cue="saltar"),
            T("muelle · imán · reloj", (540, 1480), tam=72, color="#495057", cue="muelle"),
        ],
    )

    e2 = Escena(
        "Al bajar la palanca, la bandeja con el pan queda enganchada abajo, y la corriente empieza a pasar.",
        corte() + [
            E(flecha((960, 980), (960, 1120), cabeza=28), color=AZUL, ancho=9, cue="palanca", capa=10),
            T("palanca", (960, 900), tam=60, color=AZUL, cue="palanca"),
            S(rect(700, 1250, 90, 60, r=10)[0], ("lineal", (0, 1250), (0, 1310), ["#e85d04", "#9d0208"]),
              cue="enganchada", capa=8),
            T("imán", (745, 1390), tam=70, color="#e85d04", cue="enganchada"),
            T("¡corriente!", (540, 600), tam=90, color="#f77f00", cue="corriente"),
        ],
    )

    e3 = Escena(
        "Los hilos del interior están hechos de una aleación especial, que se pone al rojo vivo, y alcanza "
        "cientos de grados.",
        corte(rojo=True) + [
            T("al rojo vivo", (540, 600), tam=100, color="#e85d04", cue="rojo"),
            T("¡cientos de grados!", (540, 1440), tam=88, color=ROJO, cue="cientos"),
        ],
        camara=[(0.0, 540, 1000, 1.0), ("hilos", 420, 980, 1.35), ("cientos", 540, 1000, 1.0)],
    )

    e4 = Escena(
        "Ese calor provoca la reacción de Maillard: los azúcares y las proteínas del pan cambian, y aparecen "
        "el color dorado y ese olor tan rico.",
        pan(330, 1220, 300, 380, cue="calor", capa=1) + pan(760, 1220, 300, 380, cue="dorado", capa=1, tostado=1.0)
        + [
            E(flecha((500, 1030), (590, 1030), cabeza=30), color="#f77f00", ancho=10, cue="cambian", capa=5),
            T("reacción de Maillard", (540, 600), tam=88, color="#b5651d", cue="Maillard"),
            T("azúcares + proteínas", (540, 700), tam=66, color="#495057", cue="azúcares"),
            *calor(760, 820, n=3, sep=50, cue="olor", alto=110),
        ],
    )

    lamina = {"tipo": "giro_a", "cue": "doblaba", "ang": -18, "dur": 1.2, "pivot": (300, 1250)}
    e5 = Escena(
        "Mientras, un pequeño temporizador cuenta el tiempo. En las tostadoras antiguas, era una lámina de metal "
        "que se doblaba con el calor.",
        [
            *reloj(540, 830, 160, h=12, m=0, cue="temporizador",
                   anim_agujas={"tipo": "girar", "cue": "temporizador", "vel": 60, "pivot": (540, 830)}),
            S(rect(300, 1230, 480, 22, r=8)[0], "#e63946", cue="lámina", capa=2, anim=lamina),
            S(rect(300, 1252, 480, 22, r=8)[0], "#4ea8de", cue="lámina", capa=2, anim=lamina),
            L(rect(300, 1230, 480, 44, r=8), cue="lámina", capa=3, anim=lamina),
            S(rect(250, 1200, 60, 110, r=10)[0], "#495057", cue="lámina", capa=4),
            T("lámina de dos metales", (540, 1420), tam=72, color="#495057", cue="lámina"),
            *calor(560, 1350, n=4, sep=60, cue="calor", alto=80),
        ],
    )

    muelle = [(930, 1290)]
    for i in range(1, 11):
        muelle.append((930 + (22 if i % 2 else -22), 1290 - i * 40))
    salta = {"tipo": "mover", "cue": "lanza", "dy": -300, "dur": 0.5, "rebote": True}
    e6 = Escena(
        "Cuando llega la hora, suelta el enganche, y un muelle lanza el pan hacia arriba. ¡Pop!",
        [
            *[setattr(x, "anim", salta) or x for x in pan(540, 1300, 300, 380, capa=2)],
            E([np.array(muelle)], color="#868e96", ancho=10, cue="muelle", capa=3, temb=0),
            T("muelle", (930, 820), tam=72, color="#868e96", cue="muelle"),
            T("¡POP!", (540, 600), tam=170, color=ROJO, cue="Pop"),
        ],
    )

    e7 = Escena(
        "La primera tostadora que saltaba sola la patentó Charles Strite en mil novecientos diecinueve. "
        "Estaba harto de las tostadas quemadas de la cafetería de su trabajo.",
        tostadora(540, 1050) + [
            T("1919", (540, 520), tam=150, color=ROJO, cue="diecinueve"),
            T("Charles Strite", (540, 650), tam=82, cue="Charles"),
            T("¡harto de tostadas quemadas!", (540, 1480), tam=72, color="#495057", cue="quemadas"),
        ],
    )

    e8 = pregunta("¿Cómo te gusta la tostada: doradita, o casi quemada? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, e8, cta()]
