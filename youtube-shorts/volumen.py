"""Piezas con volumen (pseudo-3D) para el motor doodle: isometría, cajas, cilindros,
esferas, discos y sombras. Cada función devuelve una lista de elementos E."""
import colorsys
import math

import numpy as np

from doodle import TINTA, E, elipse, rect


# ------------------------------------------------------------- color
def _hls(h):
    from doodle import rgb
    r, g, b = [c / 255 for c in rgb(h)]
    return colorsys.rgb_to_hls(r, g, b)


def _hex(h, l, s):
    r, g, b = colorsys.hls_to_rgb(h, max(0, min(1, l)), max(0, min(1, s)))
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))


def luz(c, f):
    """Aclara (f>0) u oscurece (f<0) un color."""
    h, l, s = _hls(c)
    return _hex(h, l + f * (1 - l) if f > 0 else l * (1 + f), s)


# ------------------------------------------------------------- formas
def S(poly, pintura, cue=None, delay=0.0, alfa=255, capa=0, anim=None, blur=0, aparicion="fade"):
    """Elemento sólido (cara pintada) con color plano o degradado."""
    if isinstance(poly, np.ndarray):
        poly = [poly]
    return E(tipo="solido", poly=poly, pintura=pintura, cue=cue, delay=delay, alfa=alfa, capa=capa,
             anim=anim, blur=blur, aparicion=aparicion)


def L(trazos, cue=None, ancho=6, color=TINTA, capa=0, anim=None, vel=2400, delay=0.0, temb=1.6):
    return E(trazos, cue=cue, ancho=ancho, color=color, capa=capa, anim=anim, vel=vel, delay=delay, temb=temb)


def sombra(cx, cy, rx, ry, cue=None, capa=-5, alfa=70, anim=None):
    return S(elipse(cx, cy, rx, ry, 0, 360)[0], "#000000", cue=cue, alfa=alfa, capa=capa, blur=max(6, ry * 0.5),
             anim=anim)


def esfera(cx, cy, r, color, cue=None, capa=0, anim=None, borde=True, brillo=True):
    els = [S(elipse(cx, cy, r, r, 0, 360)[0],
             ("radial", (cx - r * 0.35, cy - r * 0.4), r * 1.45, [luz(color, 0.55), color, luz(color, -0.45)],
              [0.0, 0.45, 1.0]), cue=cue, capa=capa, anim=anim)]
    if brillo:
        els.append(S(elipse(cx - r * 0.35, cy - r * 0.42, r * 0.28, r * 0.18, 0, 360, rot=-30)[0], "#ffffff",
                     alfa=170, capa=capa, anim=anim, blur=r * 0.05))
    if borde:
        els.append(L(elipse(cx, cy, r, r), cue=cue, capa=capa, anim=anim, ancho=max(4, min(7, r / 14))))
    return els


def cilindro(cx, top, rx, ry, h, color, cue=None, capa=0, anim=None, tapa=None, borde=True):
    """Cilindro vertical: lateral con degradado y tapa elíptica."""
    a = np.radians(np.linspace(0, 180, 40))
    fondo = np.c_[cx + rx * np.cos(a), top + h + ry * np.sin(a)]
    lateral = np.vstack([[(cx - rx, top), (cx + rx, top)], [(cx + rx, top + h)], fondo, [(cx - rx, top + h)]])
    els = [
        S(lateral, ("lineal", (cx - rx, 0), (cx + rx, 0),
                    [luz(color, -0.25), luz(color, 0.35), color, luz(color, -0.5)], [0, 0.3, 0.6, 1]),
          cue=cue, capa=capa, anim=anim),
        S(elipse(cx, top, rx, ry, 0, 360)[0], tapa or luz(color, 0.3), cue=cue, capa=capa, anim=anim),
    ]
    if borde:
        els.append(L(elipse(cx, top, rx, ry) + [np.array([(cx - rx, top), (cx - rx, top + h)]),
                                                np.array([(cx + rx, top), (cx + rx, top + h)]),
                                                elipse(cx, top + h, rx, ry, 0, 180)[0]],
                     cue=cue, capa=capa, anim=anim))
    return els


def disco(cx, cy, rx, ry, grosor, color, cue=None, capa=0, anim=None, borde=True):
    return cilindro(cx, cy, rx, ry, grosor, color, cue=cue, capa=capa, anim=anim, borde=borde)


# ------------------------------------------------------------- isometría
class Iso:
    def __init__(self, ox, oy, esc=1.0, ang=30):
        self.ox, self.oy, self.esc = ox, oy, esc
        self.c, self.s = math.cos(math.radians(ang)), math.sin(math.radians(ang))

    def p(self, x, y, z):
        return (self.ox + (x - y) * self.c * self.esc, self.oy + ((x + y) * self.s - z) * self.esc)

    def pts(self, lista):
        return np.array([self.p(*q) for q in lista])

    def plano(self, origen, eu, ev):
        """Devuelve f(trazos2d) que lleva coordenadas (u, v) de un plano 3D a la pantalla."""
        o, eu, ev = np.array(origen, float), np.array(eu, float), np.array(ev, float)

        def f(trazos):
            out = []
            for t in trazos:
                t = np.asarray(t, float)
                q = o + np.outer(t[:, 0], eu) + np.outer(t[:, 1], ev)
                out.append(np.array([self.p(*r) for r in q]))
            return out
        return f

    def frente(self, x, y, z, w, d, h):
        """Plano de la cara frontal (y = y+d): u hacia la derecha, v hacia abajo, origen arriba-izquierda."""
        return self.plano((x, y + d, z + h), (1, 0, 0), (0, 0, -1))

    def lado(self, x, y, z, w, d, h):
        """Cara lateral derecha (x = x+w): u hacia el fondo, v hacia abajo."""
        return self.plano((x + w, y + d, z + h), (0, -1, 0), (0, 0, -1))

    def arriba(self, x, y, z, w, d, h):
        return self.plano((x, y, z + h), (1, 0, 0), (0, 1, 0))

    def caja(self, x, y, z, w, d, h, color, cue=None, capa=0, anim=None, borde=True, rayado=True,
             colores=None):
        P = self.p
        top = self.pts([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)])
        fr = self.pts([(x, y + d, z + h), (x + w, y + d, z + h), (x + w, y + d, z), (x, y + d, z)])
        la = self.pts([(x + w, y + d, z + h), (x + w, y, z + h), (x + w, y, z), (x + w, y + d, z)])
        ct, cf, cl = colores or (luz(color, 0.35), color, luz(color, -0.35))
        els = [
            S(top, ("lineal", tuple(top[0]), tuple(top[2]), [luz(ct, 0.15), ct]), cue=cue, capa=capa, anim=anim),
            S(fr, ("lineal", tuple(fr[0]), tuple(fr[2]), [luz(cf, 0.12), luz(cf, -0.08)]), cue=cue, capa=capa,
              anim=anim),
            S(la, ("lineal", tuple(la[0]), tuple(la[2]), [cl, luz(cl, -0.2)]), cue=cue, capa=capa, anim=anim),
        ]
        if borde:
            tr = [np.vstack([top, top[:1]]),
                  np.array([P(x, y + d, z + h), P(x, y + d, z)]),
                  np.array([P(x + w, y + d, z + h), P(x + w, y + d, z)]),
                  np.array([P(x + w, y, z + h), P(x + w, y, z)]),
                  np.array([P(x, y + d, z), P(x + w, y + d, z), P(x + w, y, z)])]
            els.append(L(tr, cue=cue, capa=capa, anim=anim, vel=3200))
        return els
