"""Piezas reutilizables para los vídeos del canal Crecimint."""
import math

import numpy as np

from doodle import E, Escena, T, arco, circulo, curva, elipse, flecha, linea, rect
from volumen import Iso, L, S, cilindro, disco, esfera, luz, sombra

CANAL = "CRECIMINT"
VOZ, VELOCIDAD = "em_alex", 1.05
ROJO, AZUL, NARANJA, AMARILLO = "#e63946", "#3a86ff", "#f4a261", "#ffc300"
VERDE, MENTA, GRIS, PIEL, MARRON = "#2a9d8f", "#2ec4b6", "#adb5bd", "#f1c27d", "#6f4518"
ISO_R = (math.sqrt(2) * math.cos(math.radians(30)), math.sqrt(2) * math.sin(math.radians(30)))
HASHTAGS_YT = "#shorts #curiosidades #ciencia #sabiasque #datoscuriosos #comofunciona #crecimint"
HASHTAGS_TT = "#curiosidades #sabiasque #ciencia #datoscuriosos #aprendeentiktok #fyp #parati #crecimint"


def ell(cx, cy, rx, ry, rot=0):
    return elipse(cx, cy, rx, ry, 0, 360, rot=rot)[0]


def punto(f, u, v):
    return tuple(f([np.array([(float(u), float(v))])])[0][0])


def tubo(pts, color, ancho=22, cue=None, capa=0, vel=2200, delay=0.0, suave=True):
    """Tubería con volumen: trazo grueso de color + brillo + contorno."""
    tr = curva(pts, n=10) if suave else [np.array(pts, float)]
    els = [
        E(tr, color=luz(color, -0.45), ancho=ancho + 6, cue=cue, capa=capa, vel=vel, delay=delay, temb=0.6),
        E(tr, color=color, ancho=ancho, cue=cue, capa=capa, vel=vel, delay=delay, temb=0.6, sonido=False),
        E([t + np.array([-ancho * 0.18, -ancho * 0.18]) for t in tr], color=luz(color, 0.55), ancho=ancho * 0.28,
          cue=cue, capa=capa, vel=vel, delay=delay, temb=0.6, alfa=200, sonido=False),
    ]
    for e in els[1:]:
        e.con_anterior = True
    return els


def serpentin(x0, x1, y0, y1, n, vertical=False):
    """Puntos de un serpentín (zig-zag con curvas)."""
    pts = []
    if not vertical:
        for i in range(n + 1):
            y = y0 + (y1 - y0) * i / n
            pts += [(x0, y), (x1, y)] if i % 2 == 0 else [(x1, y), (x0, y)]
    else:
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            pts += [(x, y0), (x, y1)] if i % 2 == 0 else [(x, y1), (x, y0)]
    return pts


def comida(cx, base, ancho, alto, cue=None, capa=0, anim=None, color=NARANJA):
    c = curva([(cx - ancho, base), (cx - ancho * 0.8, base - alto * 0.75), (cx, base - alto),
               (cx + ancho * 0.8, base - alto * 0.75), (cx + ancho, base)])[0]
    fondo = ell(cx, base, ancho, ancho * 0.22)
    poly = np.vstack([c, fondo[:len(fondo) // 2]])
    return [
        S(poly, ("radial", (cx - ancho * 0.3, base - alto * 0.8), ancho * 1.4,
                 [luz(color, 0.45), color, luz(color, -0.35)], [0, 0.5, 1]), cue=cue, capa=capa, anim=anim),
        L([c], cue=cue, capa=capa, anim=anim, ancho=6),
    ]


def vapor(cx, top, n=3, sep=45, capa=0, cue=None, color="#9aa0a6", alto=120):
    tr = []
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * sep
        tr += curva([(x, top), (x - 14, top - alto / 3), (x + 10, top - 2 * alto / 3), (x - 6, top - alto)])
    return [L(tr, color=color, ancho=5, capa=capa, cue=cue)]


def calor(cx, cy, n=3, sep=40, cue=None, capa=0, alto=90, delay=0.0):
    """Ondas rojas de calor que suben."""
    tr = []
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * sep
        tr += curva([(x, cy), (x - 12, cy - alto / 3), (x + 12, cy - 2 * alto / 3), (x, cy - alto)])
    return [E(tr, color=ROJO, ancho=7, cue=cue, capa=capa, delay=delay)]


def termometro(cx, top, alto, nivel, cue=None, capa=0, color=ROJO, delay=0.4, ticks=True):
    """Termómetro de cristal; nivel = fracción 0..1 del tubo que se llena."""
    els = [sombra(cx + 15, top + alto + 75, 80, 14, cue=cue)]
    els += cilindro(cx, top, 40, 13, alto, "#eef3f6", cue=cue, capa=capa)
    h = (alto - 40) * nivel
    y_fin = top + alto + 10
    els.append(S(rect(cx - 17, y_fin - h, 34, h + 10, r=17)[0],
                 ("lineal", (cx - 17, 0), (cx + 17, 0), [luz(color, 0.4), color, luz(color, -0.4)]),
                 cue=cue, delay=delay, capa=capa + 1, aparicion="abajo_arriba"))
    els += esfera(cx, top + alto + 18, 58, color, cue=cue, capa=capa + 2)
    els.append(S(rect(cx - 10, top + 15, 7, alto - 40, r=3)[0], "#ffffff", alfa=150, cue=cue, capa=capa + 3))
    if ticks:
        tr = []
        for i in range(5):
            y = top + 40 + i * (alto - 80) / 4
            tr += linea((cx + 50, y), (cx + 75, y))
        els.append(L(tr, cue=cue, capa=capa + 3, ancho=5))
    return els


def llama(cx, base, tam=1.0, cue=None, capa=0, delay=0.0):
    a = {"tipo": "vibrar", "cue": cue or 0.0, "amp": 3 * tam, "freq": 7}
    ext = curva([(cx - 45 * tam, base), (cx - 50 * tam, base - 50 * tam), (cx - 15 * tam, base - 100 * tam),
                 (cx, base - 150 * tam), (cx + 15 * tam, base - 100 * tam), (cx + 50 * tam, base - 50 * tam),
                 (cx + 45 * tam, base)])[0]
    inte = curva([(cx - 22 * tam, base), (cx - 25 * tam, base - 35 * tam), (cx, base - 85 * tam),
                  (cx + 25 * tam, base - 35 * tam), (cx + 22 * tam, base)])[0]
    return [
        S(ext, ("lineal", (0, base), (0, base - 150 * tam), ["#e85d04", "#ffba08"]), cue=cue, delay=delay,
          capa=capa, anim=a),
        S(inte, ("lineal", (0, base), (0, base - 85 * tam), ["#ffd166", "#fff3b0"]), cue=cue, delay=delay,
          capa=capa + 1, anim=a),
    ]


def reloj(cx, cy, r, h=10, m=10, cue=None, capa=0, anim_agujas=None, color="#ffffff", borde_color="#e63946"):
    els = [sombra(cx + 10, cy + r + 18, r * 0.9, r * 0.16, cue=cue)]
    els += disco(cx, cy, r, r * 0.92, 18, borde_color, cue=cue, capa=capa)
    els.append(S(ell(cx, cy, r * 0.84, r * 0.77), ("radial", (cx - r * 0.3, cy - r * 0.3), r * 1.2,
                                                  ["#ffffff", color, "#dee2e6"]), cue=cue, capa=capa + 1))
    tr = []
    for i in range(12):
        a = math.radians(i * 30)
        tr += linea((cx + r * 0.68 * math.sin(a), cy - r * 0.62 * math.cos(a)),
                    (cx + r * 0.78 * math.sin(a), cy - r * 0.71 * math.cos(a)))
    els.append(L(tr, cue=cue, capa=capa + 2, ancho=5))
    ah, am = math.radians((h % 12) * 30 + m * 0.5), math.radians(m * 6)
    els.append(E(linea((cx, cy), (cx + r * 0.42 * math.sin(ah), cy - r * 0.38 * math.cos(ah))), ancho=11,
                 cue=cue, capa=capa + 3, anim=anim_agujas))
    els.append(E(linea((cx, cy), (cx + r * 0.66 * math.sin(am), cy - r * 0.6 * math.cos(am))), ancho=7,
                 cue=cue, capa=capa + 3, anim=dict(anim_agujas, vel=anim_agujas.get("vel", 0) * 12,
                                                   pivot=(cx, cy)) if anim_agujas else None))
    els += esfera(cx, cy, 10, "#212529", cue=cue, capa=capa + 4, borde=False, brillo=False)
    return els


def check(cx, cy, tam=1.0, cue=None, capa=40, color=VERDE, delay=0.0):
    return E([np.array([(cx - 50 * tam, cy), (cx - 15 * tam, cy + 40 * tam), (cx + 60 * tam, cy - 55 * tam)])],
             color=color, ancho=16 * tam, cue=cue, capa=capa, delay=delay)


def cruz(cx, cy, tam=1.0, cue=None, capa=40, color=ROJO, delay=0.0):
    return E(linea((cx - 60 * tam, cy - 60 * tam), (cx + 60 * tam, cy + 60 * tam))
             + linea((cx + 60 * tam, cy - 60 * tam), (cx - 60 * tam, cy + 60 * tam)),
             color=color, ancho=16 * tam, cue=cue, capa=capa, delay=delay)


def persona(cx, pies, alto=680, camisa="#ffb4a2", pantalon="#1d3557", cue=None, capa=1, pelo=None):
    """Persona sencilla con volumen (maniquí)."""
    k = alto / 680
    cab = 55 * k
    y_cab = pies - alto + cab
    t0, t1 = y_cab + cab + 5 * k, pies - 270 * k
    els = [sombra(cx + 5, pies + 5, 85 * k, 14 * k, cue=cue)]
    for dx in (-23, 21):
        x = cx + dx * k
        els.append(S(rect(x - 19 * k, t1, 38 * k, 270 * k, r=16 * k)[0],
                     ("lineal", (x - 19 * k, 0), (x + 19 * k, 0), [luz(pantalon, 0.35), pantalon]), cue=cue, capa=capa))
    for dx in (-82, 50):
        x = cx + dx * k
        els.append(S(rect(x, t0 + 10 * k, 32 * k, 230 * k, r=16 * k)[0],
                     ("lineal", (x, 0), (x + 32 * k, 0), [luz(camisa, 0.3), luz(camisa, -0.15)]), cue=cue, capa=capa))
    els.append(S(rect(cx - 53 * k, t0, 106 * k, t1 - t0 + 20 * k, r=30 * k)[0],
                 ("lineal", (cx - 53 * k, 0), (cx + 53 * k, 0), [luz(camisa, 0.3), camisa, luz(camisa, -0.3)]),
                 cue=cue, capa=capa + 1))
    els += esfera(cx, y_cab, cab, PIEL, cue=cue, capa=capa + 2)
    if pelo:
        els.append(S(np.vstack([arco(cx, y_cab, cab * 1.02, 185, 355)[0]]), pelo, cue=cue, capa=capa + 3))
    contorno = (rect(cx - 53 * k, t0, 106 * k, t1 - t0 + 20 * k, r=30 * k)
                + rect(cx - 42 * k, t1, 38 * k, 270 * k, r=16 * k) + rect(cx + 2 * k, t1, 38 * k, 270 * k, r=16 * k)
                + rect(cx - 82 * k, t0 + 10 * k, 32 * k, 230 * k, r=16 * k)
                + rect(cx + 50 * k, t0 + 10 * k, 32 * k, 230 * k, r=16 * k))
    els.append(L(contorno, cue=cue, capa=capa + 2, vel=3400, ancho=5))
    return els


def coche(cx, cy, color=ROJO, cue=None, capa=1, anim=None, esc=1.0):
    """Coche isométrico sencillo, centrado aprox. en (cx, cy)."""
    w, d, h = 300 * esc, 140 * esc, 70 * esc
    iso = Iso(cx - (w - d) * 0.433 * 1.0, cy - ((w + d) * 0.5 - h - 60 * esc) / 2)
    els = [S(iso.pts([(-15, -10, 0), (w + 15, -10, 0), (w + 15, d + 20, 0), (-15, d + 20, 0)]), "#000000",
             alfa=60, blur=16, capa=capa - 1, cue=cue, anim=anim)]
    els += iso.caja(0, 0, 18 * esc, w, d, h, color, cue=cue, capa=capa, anim=anim)
    els += iso.caja(70 * esc, 10 * esc, 18 * esc + h, 150 * esc, d - 20 * esc, 55 * esc, luz(color, 0.15), cue=cue,
                    capa=capa + 1, anim=anim, colores=(luz(color, 0.4), "#9ad1f5", "#6fb3e0"))
    fr = iso.frente(0, 0, 18 * esc, w, d, h)
    for u in (65 * esc, 235 * esc):
        rueda = fr(circulo(u, h + 5 * esc, 34 * esc))[0]
        els.append(S(rueda, ("radial", tuple(rueda.mean(axis=0)), 40 * esc, ["#6c757d", "#212529"]), cue=cue,
                     capa=capa + 2, anim=anim))
        els.append(S(fr(circulo(u, h + 5 * esc, 13 * esc))[0], "#ced4da", cue=cue, capa=capa + 3, anim=anim))
        els.append(L([rueda], cue=cue, capa=capa + 3, anim=anim, ancho=5))
    faro = fr(rect(w - 40 * esc, 18 * esc, 30 * esc, 18 * esc, r=5))[0]
    els.append(S(faro, "#fff3b0", cue=cue, capa=capa + 2, anim=anim))
    return els


def pregunta(texto, icono=None):
    """Escena de pregunta final para los comentarios."""
    burbuja = ell(560, 1250, 300, 135)
    cola = np.array([(400, 1340), (330, 1460), (500, 1365)])
    els = list(icono or [])
    els += [
        T("?", (540, 640), tam=260, color=ROJO, cue=0.2),
        S(burbuja, "#000000", alfa=45, blur=20, capa=-1, cue="comentarios"),
        S([burbuja, cola], "#ffffff", cue="comentarios", capa=4),
        L([burbuja, cola], cue="comentarios", capa=5),
        T("¡Comenta!", (560, 1265), tam=110, color=ROJO, cue="comentarios", delay=0.3, capa=60),
    ]
    return Escena(texto, els)


def cta():
    """Cierre del canal: suscríbete, campanita y comparte."""
    hoja = curva([(540, 620), (470, 560), (450, 470), (500, 390), (540, 360), (580, 390), (630, 470),
                  (610, 560), (540, 620)])[0]
    boton = rect(230, 860, 620, 150, r=75)[0]
    campana = curva([(250, 1330), (275, 1300), (282, 1220), (300, 1170), (330, 1150), (360, 1170), (378, 1220),
                     (385, 1300), (410, 1330), (250, 1330)])[0]
    ring = {"tipo": "rotar", "cue": "campanita", "amp": 22, "freq": 3.2, "pivot": (330, 1145)}
    cursor = np.array([(0, 0), (0, 92), (24, 70), (42, 108), (58, 100), (40, 64), (72, 62)], float) + (785, 955)
    nodos = [(720, 1170), (860, 1240), (720, 1310)]
    return Escena(
        "Si te ha gustado, suscríbete a Crecimint y dale a la campanita para no perderte ningún vídeo. "
        "Y compártelo con alguien que todavía no lo sepa.",
        [
            S(hoja, ("lineal", (480, 380), (600, 610), ["#80ed99", MENTA, "#168a7e"]), capa=1),
            L([hoja, np.array([(540, 610), (540, 400)]), np.array([(540, 520), (590, 470)]),
               np.array([(540, 470), (495, 430)])], capa=2),
            T(CANAL, (540, 730), tam=120, color="#168a7e", fuente="Nunito-ExtraBold.ttf", cue=0.3),
            S(boton, "#000000", alfa=60, blur=18, capa=0, cue="suscríbete"),
            S(boton, ("lineal", (0, 860), (0, 1010), ["#ff4d4d", "#d90429"]), cue="suscríbete", capa=1),
            L([boton], cue="suscríbete", capa=2),
            T("SUSCRÍBETE", (540, 935), tam=80, color="#ffffff", fuente="Nunito-ExtraBold.ttf", cue="suscríbete",
              capa=10),
            S(boton, ("lineal", (0, 860), (0, 1010), ["#ced4da", "#868e96"]), cue="Crecimint", delay=0.6, capa=11),
            T("SUSCRITO", (540, 935), tam=80, color="#ffffff", fuente="Nunito-ExtraBold.ttf", cue="Crecimint",
              delay=0.6, capa=12),
            S(cursor, "#ffffff", cue="Crecimint", delay=0.2, capa=20),
            L([np.vstack([cursor, cursor[:1]])], cue="Crecimint", delay=0.2, capa=21, ancho=5, vel=4000),
            L(circulo(785, 955, 28) + circulo(785, 955, 50), cue="Crecimint", delay=0.55, capa=19, color=ROJO, ancho=4),
            S(campana, ("lineal", (250, 0), (410, 0), ["#ffe066", AMARILLO, "#d4a017"]), cue="campanita", capa=3,
              anim=ring),
            *esfera(330, 1345, 18, "#d4a017", cue="campanita", capa=2, anim=ring, borde=False),
            L([campana, *circulo(330, 1138, 12)], cue="campanita", capa=4, anim=ring),
            E(arco(330, 1240, 125, 200, 245) + arco(330, 1240, 125, -65, -20)
              + arco(330, 1240, 160, 200, 245) + arco(330, 1240, 160, -65, -20),
              color=AMARILLO, ancho=7, cue="campanita", delay=0.3, capa=5),
            T("ACTIVA LA", (330, 1440), tam=60, cue="campanita", fuente="Nunito-ExtraBold.ttf", color="#495057"),
            T("CAMPANITA", (330, 1505), tam=60, cue="campanita", fuente="Nunito-ExtraBold.ttf", color="#495057"),
            E(linea(nodos[0], nodos[1]) + linea(nodos[1], nodos[2]), cue="compártelo", ancho=10, color=VERDE, capa=3),
            *[x for n in nodos for x in esfera(n[0], n[1], 32, VERDE, cue="compártelo", capa=4)],
            T("COMPARTE", (790, 1470), tam=60, cue="compártelo", fuente="Nunito-ExtraBold.ttf", color="#495057"),
        ],
    )


def metadatos(titulo, descripcion, etiquetas, texto_tiktok):
    return {
        "titulo": titulo,
        "descripcion": descripcion + "\n\nSuscríbete a Crecimint 🔔 para más curiosidades.\n\n" + HASHTAGS_YT,
        "etiquetas": etiquetas + ["curiosidades", "ciencia", "sabías que", "crecimint"],
        "categoria": "28",
        "privacidad": "private",
        "tiktok": texto_tiktok + "\n\n" + HASHTAGS_TT,
    }
