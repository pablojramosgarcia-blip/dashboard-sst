"""El código QR: puedes romper un trozo y sigue funcionando."""
import numpy as np
import qrcode

from doodle import E, Escena, T, arco, circulo, curva, flecha, linea, rect
from volumen import Iso, L, S, esfera, luz, sombra
from videos.comun import (AZUL, ROJO, VELOCIDAD, VERDE, VOZ, check, cta, ell, metadatos, pregunta)

REALISTA = True
SLUG = "014-codigo-qr"
VOZ, VELOCIDAD = VOZ, VELOCIDAD
YOUTUBE = metadatos(
    "Puedes ROMPER un código QR y sigue funcionando 🤯",
    "Cada cuadradito es un bit, los tres cuadrados grandes orientan a la cámara y la corrección de errores "
    "permite leerlo aunque falte hasta un 30%. Lo inventó Masahiro Hara en 1994… inspirado en el juego del go. "
    "⚫⚪\n\n¿Cuántos QR escaneas a la semana? Te leo 👇",
    ["código QR", "QR", "tecnología", "inventos", "cómo funciona"],
    "Puedes ROMPER un código QR y sigue funcionando 🤯 ¿Sabías esto? 👇",
)

_q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=0, version=2)
_q.add_data("CRECIMINT")
_q.make(fit=False)
MATRIZ = np.array(_q.get_matrix(), dtype=bool)
N = MATRIZ.shape[0]


def tarjeta_qr(cx, cy, lado=560, cue=None, roto=False, capa=0, resaltar_esquinas=False, mostrar=None):
    m = lado / (N + 4)
    x0, y0 = cx - lado / 2 + 2 * m, cy - lado / 2 + 2 * m
    tarjeta = rect(cx - lado / 2, cy - lado / 2, lado, lado, r=24)[0]
    if roto:
        corte = curva([(cx + lado * 0.05, cy + lado / 2), (cx + lado * 0.12, cy + lado * 0.3),
                       (cx + lado * 0.25, cy + lado * 0.22), (cx + lado * 0.3, cy + lado * 0.08),
                       (cx + lado / 2, cy + lado * 0.02)])[0]
        tarjeta = np.vstack([[(cx - lado / 2, cy - lado / 2), (cx + lado / 2, cy - lado / 2)],
                             corte[::-1], [(cx - lado / 2, cy + lado / 2)]])
        from shapely.geometry import Point, Polygon
        poly_t = Polygon(tarjeta)
    cuadros = []
    for i in range(N):
        for j in range(N):
            if not MATRIZ[i, j]:
                continue
            x, y = x0 + j * m, y0 + i * m
            if roto and not poly_t.contains(Point(x + m / 2, y + m / 2)):
                continue
            if mostrar is not None and not mostrar(i, j):
                continue
            cuadros.append(np.array([(x, y), (x + m, y), (x + m, y + m), (x, y + m)]))
    els = [
        S(tarjeta + np.array([14, 22]), "#000000", alfa=50, blur=20, cue=cue, capa=capa - 1),
        S(tarjeta, ("lineal", (0, cy - lado / 2), (0, cy + lado / 2), ["#ffffff", "#f1f3f5"]), cue=cue, capa=capa),
        S(cuadros, "#111111", cue=cue, capa=capa + 1),
        L([np.vstack([tarjeta, tarjeta[:1]])], cue=cue, capa=capa + 2),
    ]
    if resaltar_esquinas:
        for (i, j) in [(0, 0), (0, N - 7), (N - 7, 0)]:
            x, y = x0 + j * m, y0 + i * m
            els.append(S(rect(x - 10, y - 10, 7 * m + 20, 7 * m + 20, r=14)[0], "#ffd60a", alfa=130, blur=8,
                         cue=resaltar_esquinas, capa=capa + 3))
    return els, (x0, y0, m)


def escenas():
    qr1, _ = tarjeta_qr(540, 1000, roto=True)
    e1 = Escena(
        "Puedes romper un trozo de un código QR, y seguirá funcionando. ¿Cómo es posible?",
        qr1 + [
            T("¡y sigue funcionando!", (540, 560), tam=88, color=VERDE, cue="funcionando"),
            T("¿cómo?", (540, 1440), tam=120, color=ROJO, cue="posible"),
        ],
    )

    qr2, (x0, y0, m) = tarjeta_qr(540, 860, lado=460)
    fila = N - 6
    cols = list(range(N - 9, N - 1))
    marco = rect(x0 + cols[0] * m - 4, y0 + fila * m - 4, len(cols) * m + 8, m + 8, r=4)[0]
    tira = []
    for k, j in enumerate(cols):
        x = 140 + k * 100
        negro = MATRIZ[fila, j]
        tira.append(S(rect(x, 1220, 92, 92, r=10)[0], "#111111" if negro else "#ffffff", cue="cuadradito", capa=5))
        tira.append(T("1" if negro else "0", (x + 46, 1380), tam=70, color=ROJO if negro else AZUL,
                      cue="uno" if negro else "cero", fuente="Nunito-ExtraBold.ttf"))
    tira.append(L([rect(140 + k * 100, 1220, 92, 92, r=10)[0] for k in range(len(cols))], cue="cuadradito", capa=6))
    e2 = Escena(
        "Cada cuadradito es un bit: negro significa uno, y blanco, cero. Juntos forman un mensaje, como la "
        "dirección de una página web.",
        qr2 + tira + [
            E([np.vstack([marco, marco[:1]])], color="#ffd60a", ancho=8, cue="cuadradito", capa=10),
            E(flecha((540, 1110), (540, 1190), cabeza=26), color="#ffd60a", ancho=8, cue="cuadradito", capa=10),
            T("1 = negro · 0 = blanco", (540, 1500), tam=78, color="#495057", cue="mensaje"),
        ],
    )

    qr3, _ = tarjeta_qr(540, 1000, resaltar_esquinas="esquinas")
    marco = []
    for sx, sy in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
        cx, cy = 540 + sx * 360, 1000 + sy * 360
        marco.append(np.array([(cx, cy - sy * 90), (cx, cy), (cx - sx * 90, cy)]))
    e3 = Escena(
        "Los tres cuadrados grandes de las esquinas le dicen a la cámara dónde está el código, y hacia qué lado "
        "está girado.",
        qr3 + [
            E(marco, color="#06d6a0", ancho=12, cue="cámara", capa=10),
            T("¡aquí estoy!", (540, 560), tam=95, color="#e09f3e", cue="esquinas"),
            T("posición y giro", (540, 1440), tam=82, color="#495057", cue="girado"),
        ],
    )

    qr4, _ = tarjeta_qr(540, 1000, roto=True)
    e4 = Escena(
        "Y aquí está el truco: el mensaje se guarda repetido de forma inteligente. Con la corrección de errores, "
        "puede faltar hasta un treinta por ciento, y aún se lee.",
        qr4 + [
            T("corrección de errores", (540, 560), tam=82, color=AZUL, cue="corrección"),
            T("hasta un 30%", (540, 1420), tam=120, color=ROJO, cue="treinta"),
            check(840, 760, tam=1.2, cue="lee"),
        ],
    )

    cajas = []
    for k, (x, y) in enumerate([(300, 1120), (560, 1060), (820, 1120)]):
        it = Iso(x - 40, y)
        cajas += it.caja(-80, -80, 0, 160, 160, 150, "#d4a373", cue="piezas", capa=k * 3)
        fr = it.frente(-80, -80, 0, 160, 160, 150)
        cajas.append(S(fr(rect(40, 30, 80, 80))[0], "#ffffff", cue="piezas", capa=k * 3 + 1))
        cajas.append(S(fr(rect(50, 40, 60, 60))[0], "#111111", alfa=170, cue="piezas", capa=k * 3 + 2))
    e5 = Escena(
        "Lo inventó Masahiro Hara, en Japón, en mil novecientos noventa y cuatro, para seguir las piezas en las "
        "fábricas de coches.",
        cajas + [
            T("1994", (540, 560), tam=150, color=ROJO, cue="noventa"),
            T("Masahiro Hara · Japón", (540, 700), tam=78, cue="Masahiro"),
            T("fábricas de coches", (540, 1420), tam=82, color="#495057", cue="fábricas"),
        ],
    )

    tablero = []
    it = Iso(540, 900)
    tablero += it.caja(-260, -260, 0, 520, 520, 40, "#e9c46a", colores=("#f4d58d", "#d4a373", "#a47148"))
    tp = it.arriba(-260, -260, 0, 520, 520, 40)
    lineas = []
    for k in range(1, 9):
        lineas += tp([np.array([(k * 520 / 9, 20), (k * 520 / 9, 500)])])
        lineas += tp([np.array([(20, k * 520 / 9), (500, k * 520 / 9)])])
    tablero.append(E(lineas, color="#7f5539", ancho=3, capa=2))
    piedras = []
    rng = np.random.default_rng(3)
    for k in range(14):
        a, b = rng.integers(1, 9, 2)
        c = tp([np.array([(a * 520 / 9, b * 520 / 9)])])[0][0]
        piedras += esfera(c[0], c[1] - 8, 20, "#111111" if k % 2 else "#f8f9fa", cue="piedras", capa=4 + k,
                          borde=False)
    e6 = Escena(
        "Y se inspiró en un juego de mesa: el go, con sus piedras blancas y negras.",
        tablero + piedras + [
            T("el juego del go", (540, 470), tam=95, color="#7f5539", cue="go"),
            T("negro y blanco", (540, 1440), tam=82, color="#495057", cue="negras"),
        ],
    )

    e7 = pregunta("¿Cuántos códigos QR escaneas a la semana? Cuéntamelo en los comentarios.")
    return [e1, e2, e3, e4, e5, e6, e7, cta()]
