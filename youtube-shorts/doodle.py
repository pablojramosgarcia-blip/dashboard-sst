"""Motor de vídeos estilo "dibujo a mano" (whiteboard / doodle) para Shorts.

Cada vídeo se define en un módulo de `videos/` con una lista de escenas.
Cada escena tiene la narración y los elementos que se dibujan trazo a trazo,
sincronizados con palabras concretas de la narración (`cue`).
"""
import math
import re
import subprocess
import unicodedata
from pathlib import Path

import numpy as np
import skia
import soundfile as sf
from scipy.signal import butter, sosfilt
from shapely import affinity
from shapely.geometry import LineString, MultiLineString, Polygon

W, H, FPS, SR = 1080, 1920, 30, 24000
AQUI = Path(__file__).resolve().parent
FONTS = AQUI / "fonts"
TINTA = "#26262c"
TRANSICION = 0.45  # s de deslizamiento de página entre escenas
VIAJE = 140.0      # px "en el aire" entre trazos (el lápiz se levanta)
REALISTA = False   # estilo limpio: sin lápiz, sin temblor, apariciones con fundido


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ====================================================================
# Geometría "a mano"
# ====================================================================
def remuestrear(pts, paso=4.0):
    pts = np.asarray(pts, dtype=float)
    if len(pts) < 2:
        return pts
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    if d[-1] == 0:
        return pts[:1]
    n = max(2, int(d[-1] / paso) + 1)
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, pts[:, 0]), np.interp(s, d, pts[:, 1])]


def temblor(pts, rng, amp=2.0):
    """Desplaza el trazo a lo largo de su normal con ruido suave (pulso humano)."""
    pts = remuestrear(pts)
    if len(pts) < 3 or amp <= 0:
        return pts
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    t = np.gradient(pts, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
    nrm = np.c_[-t[:, 1], t[:, 0]]
    off = np.zeros(len(pts))
    for f, a in ((rng.uniform(60, 110), 0.6), (rng.uniform(18, 35), 0.4)):
        off += a * np.sin(d / f + rng.uniform(0, 6.3))
    return pts + nrm * (amp * off)[:, None]


def linea(*pts):
    return [np.array(pts, dtype=float)]


def curva(pts, n=16):
    """Spline Catmull-Rom que pasa por los puntos."""
    p = np.asarray(pts, dtype=float)
    p = np.vstack([p[0], p, p[-1]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(p[-2])
    return [np.array(out)]


def elipse(cx, cy, rx, ry, a0=-100, a1=None, rot=0):
    if a1 is None:
        a1 = a0 + 372  # pequeño sobretrazo, como al dibujar a mano
    a = np.radians(np.linspace(a0, a1, max(24, int(abs(a1 - a0) / 3))))
    x, y = rx * np.cos(a), ry * np.sin(a)
    r = math.radians(rot)
    return [np.c_[cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)]]


def circulo(cx, cy, r, a0=-100):
    return elipse(cx, cy, r, r, a0)


def arco(cx, cy, r, a0, a1):
    return elipse(cx, cy, r, r, a0, a1)


def rect(x, y, w, h, r=0):
    if r <= 0:
        return [np.array([(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y + 4)], float)]
    pts = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0),
                       (x + r, y + h - r, 90), (x + r, y + r, 180)):
        a = np.radians(np.linspace(a0, a0 + 90, 10))
        pts += list(zip(cx + r * np.cos(a), cy + r * np.sin(a)))
    pts.append(pts[0])
    pts.append((pts[0][0] + 6, pts[0][1]))
    return [np.array(pts)]


def onda(p0, p1, amp=14, lo=60, fase=0.0):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    v = p1 - p0
    L = np.hypot(*v)
    u = v / L
    n = np.array([-u[1], u[0]])
    s = np.linspace(0, L, max(20, int(L / 4)))
    return [p0 + np.outer(s, u) + np.outer(amp * np.sin(2 * np.pi * s / lo + fase), n)]


def flecha(p0, p1, cabeza=34, doble=False):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    trazos = [np.array([p0, p1])]

    def punta(a, b):
        u = (b - a) / np.hypot(*(b - a))
        n = np.array([-u[1], u[0]])
        return np.array([b - u * cabeza + n * cabeza * 0.6, b, b - u * cabeza - n * cabeza * 0.6])
    trazos.append(punta(p0, p1))
    if doble:
        trazos.append(punta(p1, p0))
    return trazos


def flecha_curva(pts, cabeza=34):
    c = curva(pts)[0]
    b, a = c[-1], c[-4]
    u = (b - a) / (np.hypot(*(b - a)) + 1e-9)
    n = np.array([-u[1], u[0]])
    return [c, np.array([b - u * cabeza + n * cabeza * 0.6, b, b - u * cabeza - n * cabeza * 0.6])]


def poligono_de(trazos):
    return Polygon(np.vstack(trazos)).buffer(0)


def relleno(forma, sep=16, angulo=35, orden="normal"):
    """Rayado en zigzag que rellena una forma (como colorear con rotulador)."""
    if not isinstance(forma, (Polygon,)) and not hasattr(forma, "geom_type"):
        forma = poligono_de(forma)
    forma = forma.buffer(-3)
    if forma.is_empty:
        return []
    c = forma.centroid
    rot = affinity.rotate(forma, -angulo, origin=c)
    x0, y0, x1, y1 = rot.bounds
    segs = []
    for i, y in enumerate(np.arange(y0 + sep / 2, y1, sep)):
        inter = rot.intersection(LineString([(x0 - 10, y), (x1 + 10, y)]))
        partes = [inter] if inter.geom_type == "LineString" else list(getattr(inter, "geoms", []))
        for g in partes:
            if g.length < 2:
                continue
            q = np.array(g.coords)
            segs.append(q if i % 2 == 0 else q[::-1])
    if orden == "abajo_arriba":
        segs = segs[::-1]
        segs = [s if i % 2 == 0 else s[::-1] for i, s in enumerate(segs)]
    trazos, actual = [], []
    for s in segs:
        if actual and np.hypot(*(actual[-1] - s[0])) > sep * 2.5:
            trazos.append(np.array(actual))
            actual = []
        actual.extend(s)
    if actual:
        trazos.append(np.array(actual))
    ml = MultiLineString([t for t in trazos if len(t) > 1])
    ml = affinity.rotate(ml, angulo, origin=c)
    return [np.array(g.coords) for g in ml.geoms]


def mover(trazos, dx=0, dy=0, esc=1.0, centro=(0, 0)):
    cx, cy = centro
    return [np.c_[(t[:, 0] - cx) * esc + cx + dx, (t[:, 1] - cy) * esc + cy + dy] for t in trazos]


# ====================================================================
# Elementos y escenas
# ====================================================================
class E:
    """Un elemento que se dibuja: trazos de tinta, relleno de rotulador o texto."""

    def __init__(self, trazos=None, color=TINTA, ancho=7, cue=None, delay=0.0, vel=1700,
                 tipo="linea", texto=None, pos=None, tam=90, fuente="Caveat-Bold.ttf",
                 anim=None, temb=2.0, alfa=255, sonido=True, capa=0, poly=None, pintura=None,
                 blur=0, aparicion="fade"):
        self.trazos_base = trazos or []
        self.color = rgb(color) if isinstance(color, str) else color
        self.ancho, self.cue, self.delay = ancho, cue, delay
        self.vel, self.tipo, self.texto, self.pos, self.tam = vel, tipo, texto, pos, tam
        self.fuente, self.anim, self.temb, self.alfa, self.sonido = fuente, anim, temb, alfa, sonido
        self.capa, self.poly, self.pintura, self.blur, self.aparicion = capa, poly, pintura, blur, aparicion
        self.inicio = 0.0
        self.dur = 0.5


def R(forma, color, cue=None, sep=18, angulo=35, orden="normal", delay=0.0, vel=4200, alfa=150, anim=None):
    """Atajo para un relleno de rotulador."""
    return E(relleno(forma, sep, angulo, orden), color=color, ancho=sep * 1.35, cue=cue, delay=delay,
             vel=vel, tipo="relleno", alfa=alfa, anim=anim, temb=1.0)


def T(texto, pos, tam=90, color=TINTA, cue=None, delay=0.0, fuente="Caveat-Bold.ttf", capa=50):
    return E(tipo="texto", texto=texto, pos=pos, tam=tam, color=color, cue=cue, delay=delay, fuente=fuente,
             capa=capa)


class Escena:
    def __init__(self, texto, elementos, camara=None, continuar=False):
        self.texto, self.elementos = texto, elementos
        self.camara = camara or [(0.0, 540, 1000, 1.0)]
        self.continuar = continuar


# ====================================================================
# Preparación (geometría, voz, tiempos)
# ====================================================================
_tf_cache = {}


def typeface(nombre):
    if nombre not in _tf_cache:
        _tf_cache[nombre] = skia.Typeface.MakeFromFile(str(FONTS / nombre))
    return _tf_cache[nombre]


def preparar_elemento(e, rng):
    if REALISTA and not getattr(e, "_real", False):
        e._real = True
        if e.tipo == "texto" and e.fuente.startswith("Caveat"):
            e.fuente, e.tam = "Nunito-ExtraBold.ttf", e.tam * 0.74
        if e.tipo == "linea":
            e.temb = 0.0
            if e.color == rgb(TINTA):
                e.color, e.ancho, e.alfa = rgb("#3d405b"), max(2.5, e.ancho * 0.5), min(e.alfa, 170)
            else:
                e.ancho = e.ancho * 0.85
        if e.tipo == "relleno":
            e.temb = 0.0
    if e.tipo == "texto":
        f = skia.Font(typeface(e.fuente), e.tam)
        e.ancho_txt = f.measureText(e.texto)
        e.L = e.ancho_txt
        e.vel_base = None
        return
    if e.tipo == "solido":
        e.path = skia.Path()
        for q in e.poly:
            q = np.asarray(q, float)
            e.path.addPoly([skia.Point(float(x), float(y)) for x, y in q], True)
        e.bounds = e.path.computeTightBounds()
        e.L = 1.0
        e.segs = []
        return
    trazos = [temblor(t, rng, e.temb) for t in e.trazos_base if len(t) > 1]
    e.trazos = trazos
    e.cums, e.paths, e.segs = [], [], []
    s = 0.0
    for t in trazos:
        c = np.r_[0, np.cumsum(np.hypot(*np.diff(t, axis=0).T))]
        e.cums.append(c)
        p = skia.Path()
        p.moveTo(*t[0])
        for x, y in t[1:]:
            p.lineTo(x, y)
        e.paths.append(p)
        e.segs.append((s, s + c[-1]))
        s += c[-1] + (VIAJE if e.tipo != "relleno" else 0)
    e.L = max(1.0, s)


def trocear_frase(texto):
    """Divide la narración por signos de puntuación para sintetizar por fragmentos."""
    partes = re.findall(r"[^,.;:?!¿¡]+[,.;:?!]*", texto)
    return [p.strip() for p in partes if norm(p)]


def sintetizar(escenas, voz, vel, kokoro_dir):
    from kokoro_onnx import Kokoro
    k = Kokoro(str(kokoro_dir / "kokoro-v1.0.onnx"), str(kokoro_dir / "voices-v1.0.bin"))
    pausas = {",": 0.10, ";": 0.18, ":": 0.22, ".": 0.30, "?": 0.32, "!": 0.30}
    for esc in escenas:
        audio, palabras, t = [], [], 0.0
        for frag in trocear_frase(esc.texto):
            a, sr = k.create(frag, voice=voz, speed=vel, lang="es")
            a = np.asarray(a, dtype=np.float32)
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz):
                a = a[max(0, nz[0] - 240):nz[-1] + 480]
            dur = len(a) / SR
            ws = frag.split()
            pesos = [len(norm(w)) + 2 for w in ws]
            acc = t
            for w, p in zip(ws, pesos):
                d = dur * p / sum(pesos)
                palabras.append((w, acc, acc + d))
                acc += d
            audio.append(a)
            t += dur
            pz = pausas.get(frag[-1], 0.05)
            audio.append(np.zeros(int(pz * SR), np.float32))
            t += pz
        esc.voz = np.concatenate(audio)
        esc.palabras = palabras
        esc.dur_habla = len(esc.voz) / SR


def tiempo_cue(esc, cue):
    if isinstance(cue, (int, float)):
        return float(cue)
    c = norm(cue)
    for w, a, _ in esc.palabras:
        if norm(w).startswith(c):
            return a
    raise ValueError(f"cue '{cue}' no encontrado en: {esc.texto}")


def programar(esc, factor):
    t = 0.15
    ultimo = 0.15
    for e in esc.elementos:
        if REALISTA:
            e.dur = (0.45 if e.tipo != "solido" or e.aparicion == "fade" else 0.8) / factor
        elif e.tipo == "texto":
            e.dur = (0.05 * len(e.texto) + 0.2) / factor
        elif e.tipo == "solido":
            e.dur = 0.5 / factor
        else:
            e.dur = max(0.2, e.L / (e.vel * factor))
        if e.cue is not None:
            e.inicio = tiempo_cue(esc, e.cue) + e.delay
        elif e.tipo == "solido" or getattr(e, "con_anterior", False):
            # el color (o una capa extra del mismo trazo) aparece a la vez que el trazo anterior
            e.inicio = ultimo + e.delay / factor
        else:
            e.inicio = t + e.delay / factor
        if getattr(e, "con_anterior", False) and e.cue is None:
            t = max(t, e.inicio + e.dur + 0.06)
        elif e.tipo != "solido":
            t = e.inicio + e.dur + 0.06
            ultimo = e.inicio
        elif e.cue is not None:
            t = max(t, e.inicio)
            ultimo = e.inicio
    return max([e.inicio + e.dur for e in esc.elementos] + [0])


def preparar(escenas, voz="em_alex", vel=1.0, kokoro_dir=None):
    rng = np.random.default_rng(7)
    for esc in escenas:
        for e in esc.elementos:
            preparar_elemento(e, rng)
    sintetizar(escenas, voz, vel, kokoro_dir)
    t0 = 0.0
    for i, esc in enumerate(escenas):
        factor = 1.0
        fin = programar(esc, factor)
        while fin > esc.dur_habla + 0.4 and factor < 1.6:
            factor *= 1.12
            fin = programar(esc, factor)
        esc.dur = max(esc.dur_habla + 0.45, fin + 0.5)
        esc.ini = t0
        esc.inicio_voz = t0
        t0 += esc.dur
        print(f"  escena {i + 1}: habla {esc.dur_habla:.1f}s, dibujo {fin:.1f}s (x{factor:.2f})")
        # resolver animaciones
        for e in esc.elementos:
            if e.anim:
                e.anim = dict(e.anim)
                e.anim["t0"] = esc.ini + (tiempo_cue(esc, e.anim["cue"]) if "cue" in e.anim else e.inicio + e.dur)
        # cámara
        esc.cam = [(tiempo_cue(esc, k[0]), k[1], k[2], k[3]) for k in esc.camara]
        esc.cam.sort(key=lambda k: k[0])
    return t0


# ====================================================================
# Render
# ====================================================================
def estudio():
    """Fondo limpio de estudio: degradado suave con suelo y viñeta."""
    y = np.linspace(0, 1, H)[:, None, None]
    x = np.linspace(-1, 1, W)[None, :, None]
    arriba, abajo = np.array(rgb("#f4f6f9"), np.float32), np.array(rgb("#dde3ea"), np.float32)
    img = arriba * (1 - y) + abajo * y
    luzc = np.exp(-((x * 0.9) ** 2 + ((y - 0.45) * 2.2) ** 2)) * 14
    vin = 1 - 0.10 * (x ** 2 + (y * 2 - 1) ** 2)
    img = (img + luzc) * vin
    rgba = np.dstack([img.clip(0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)


def papel():
    if REALISTA:
        return estudio()
    rng = np.random.default_rng(3)
    base = np.array(rgb("#f7f3ea"), dtype=np.float32)
    img = np.ones((H, W, 3), np.float32) * base
    grano = rng.normal(0, 3.2, (H, W, 1))
    manchas = rng.normal(0, 1, (H // 40 + 2, W // 40 + 2))
    manchas = np.kron(manchas, np.ones((40, 40)))[:H, :W, None]
    from scipy.ndimage import gaussian_filter
    manchas = gaussian_filter(manchas, 25) * 9
    y = np.linspace(-1, 1, H)[:, None, None]
    x = np.linspace(-1, 1, W)[None, :, None]
    vin = 1 - 0.07 * (x ** 2 + y ** 2)
    img = (img + grano + manchas) * vin
    rgba = np.dstack([img.clip(0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)


def camara(esc, t):
    if REALISTA and len(esc.cam) == 1:
        k = esc.cam[0]
        return (k[1], k[2], k[3] * (1 + 0.04 * min(1.0, t / max(esc.dur, 0.1))))
    ks = esc.cam
    prev = ks[0]
    cur = ks[0]
    for k in ks:
        if k[0] <= t:
            prev, cur = cur, k
    if cur is ks[0]:
        return cur[1:]
    a = ease((t - cur[0]) / 0.9)
    return tuple(p + (c - p) * a for p, c in zip(prev[1:], cur[1:]))


def transform_anim(canvas, e, tg):
    a = e.anim
    if not a or tg < a["t0"]:
        return
    dt = tg - a["t0"]
    rampa = ease(dt / 0.5)
    px, py = a.get("pivot", (0, 0))
    tipo = a["tipo"]
    if tipo == "rotar":
        ang = a.get("amp", 30) * math.sin(2 * math.pi * a.get("freq", 2) * dt + a.get("fase", 0)) * rampa
        canvas.rotate(ang, px, py)
    elif tipo == "mover":
        q = ease(dt / a.get("dur", 0.5))
        if a.get("rebote"):
            q = math.sin(min(1.0, dt / a.get("dur", 0.5)) * math.pi * 0.75) / math.sin(math.pi * 0.75)
        canvas.translate(a.get("dx", 0) * q, a.get("dy", 0) * q)
    elif tipo == "giro_a":
        canvas.rotate(a.get("ang", 90) * ease(dt / a.get("dur", 1.2)), px, py)
    elif tipo == "girar":
        canvas.rotate(a.get("vel", 60) * dt, px, py)
    elif tipo == "vibrar":
        amp = a.get("amp", 8) * rampa
        f = a.get("freq", 6)
        ph = a.get("fase", 0)
        canvas.translate(amp * math.sin(2 * math.pi * f * dt + ph), amp * math.sin(2 * math.pi * f * 1.37 * dt + ph * 2))
    elif tipo == "orbita":
        th = math.radians(a.get("vel", 90) * dt + a.get("fase", 0))
        canvas.translate(a.get("rx", 200) * (math.cos(th) - math.cos(math.radians(a.get("fase", 0)))),
                         a.get("ry", 100) * (math.sin(th) - math.sin(math.radians(a.get("fase", 0)))))
    elif tipo == "subir":
        canvas.translate(0, -a.get("dist", 40) * (dt % a.get("periodo", 1.5)) / a.get("periodo", 1.5))


def dibujar_elemento(canvas, e, p, tg):
    """Dibuja el elemento con progreso p (0..1). Devuelve la posición del lápiz en pantalla."""
    canvas.save()
    transform_anim(canvas, e, tg)
    pluma = None
    r, g, b = e.color
    if e.tipo == "solido":
        paint = skia.Paint(AntiAlias=True)
        pin = e.pintura
        if isinstance(pin, tuple) and pin[0] == "lineal":
            _, p0, p1, cols = pin[:4]
            pos = pin[4] if len(pin) > 4 else None
            paint.setShader(skia.GradientShader.MakeLinear(
                [skia.Point(*p0), skia.Point(*p1)], [skia.Color(*rgb(c)) for c in cols], pos))
        elif isinstance(pin, tuple) and pin[0] == "radial":
            _, c0, rad, cols = pin[:4]
            pos = pin[4] if len(pin) > 4 else None
            paint.setShader(skia.GradientShader.MakeRadial(
                skia.Point(*c0), rad, [skia.Color(*rgb(c)) for c in cols], pos))
        elif isinstance(pin, str):
            paint.setColor(skia.Color(*rgb(pin)))
        else:
            paint.setColor(skia.Color(r, g, b))
        if e.blur:
            paint.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, e.blur))
        a = e.alfa / 255.0
        bd = e.bounds
        q = ease(p)
        canvas.save()
        if e.aparicion == "abajo_arriba":
            canvas.clipRect(skia.Rect(bd.left() - 60, bd.bottom() - (bd.height() + 60) * q, bd.right() + 60, bd.bottom() + 60))
        elif e.aparicion == "izq_der":
            canvas.clipRect(skia.Rect(bd.left() - 60, bd.top() - 60, bd.left() + (bd.width() + 60) * q, bd.bottom() + 60))
        else:
            a *= q
            if REALISTA and q < 1:
                k = 0.92 + 0.08 * q
                canvas.translate(bd.centerX(), bd.centerY())
                canvas.scale(k, k)
                canvas.translate(-bd.centerX(), -bd.centerY())
        paint.setAlphaf(a)
        canvas.drawPath(e.path, paint)
        canvas.restore()
        canvas.restore()
        return None
    if e.tipo == "texto":
        f = skia.Font(typeface(e.fuente), e.tam)
        x = e.pos[0] - e.ancho_txt / 2
        y = e.pos[1] + e.tam * 0.32
        paint = skia.Paint(AntiAlias=True, Color=skia.Color(r, g, b, 255))
        canvas.save()
        if REALISTA:
            q = ease(p)
            paint.setAlphaf(q)
            canvas.translate(0, 26 * (1 - q))
            sombra_t = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(200 * q)),
                                  MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
            canvas.drawString(e.texto, x, y, f, sombra_t)
        elif p < 1:
            canvas.clipRect(skia.Rect(x - 40, y - e.tam * 1.5, x + e.ancho_txt * p + 4, y + e.tam * 0.8))
        canvas.drawString(e.texto, x, y, f, paint)
        canvas.restore()
        if p < 1 and not REALISTA:
            pluma = canvas.getTotalMatrix().mapXY(x + e.ancho_txt * p, y - e.tam * 0.25)
    else:
        paint = skia.Paint(AntiAlias=True, Color=skia.Color(r, g, b, e.alfa), StrokeWidth=e.ancho,
                           Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap,
                           StrokeJoin=skia.Paint.kRound_Join)
        if e.tipo == "relleno":
            paint.setBlendMode(skia.BlendMode.kMultiply)
        if REALISTA:
            paint.setAlphaf(e.alfa / 255.0 * ease(p))
            for path in e.paths:
                canvas.drawPath(path, paint)
            canvas.restore()
            return None
        objetivo = p * e.L
        for i, (s0, s1) in enumerate(e.segs):
            if objetivo >= s1:
                canvas.drawPath(e.paths[i], paint)
                if i + 1 < len(e.segs) and objetivo < e.segs[i + 1][0] and p < 1:
                    # lápiz en el aire hacia el siguiente trazo
                    a = (objetivo - s1) / max(1e-6, e.segs[i + 1][0] - s1)
                    q = e.trazos[i][-1] * (1 - a) + e.trazos[i + 1][0] * a
                    pluma = canvas.getTotalMatrix().mapXY(*q)
            elif objetivo > s0:
                c = e.cums[i]
                d = objetivo - s0
                k = int(np.searchsorted(c, d))
                pts = e.trazos[i][:k]
                if k < len(c):
                    a = (d - c[k - 1]) / max(1e-6, c[k] - c[k - 1])
                    fin = e.trazos[i][k - 1] * (1 - a) + e.trazos[i][k] * a
                    pts = np.vstack([pts, fin])
                if len(pts) > 1:
                    path = skia.Path()
                    path.moveTo(*pts[0])
                    for x, y in pts[1:]:
                        path.lineTo(x, y)
                    canvas.drawPath(path, paint)
                pluma = canvas.getTotalMatrix().mapXY(*pts[-1])
                break
            else:
                break
    canvas.restore()
    return pluma


def dibujar_escena(canvas, esc, tg, dx=0.0, final=False):
    tl = esc.dur if final else tg - esc.ini
    cx, cy, z = camara(esc, tl)
    canvas.save()
    canvas.translate(dx + W / 2, H / 2 + 80)
    canvas.scale(z, z)
    canvas.translate(-cx, -cy)
    pluma = None
    orden = []
    for i, e in enumerate(getattr(esc, "previos", [])):
        orden.append((e.capa, 0 if e.tipo in ("solido", "relleno") else 1, -1, i, e, 1.0))
    for i, e in enumerate(esc.elementos):
        if tl <= e.inicio:
            continue
        orden.append((e.capa, 0 if e.tipo in ("solido", "relleno") else 1, 0, i, e,
                      min(1.0, (tl - e.inicio) / e.dur)))
    orden.sort(key=lambda o: o[:4])
    for *_, e, p in orden:
        pp = dibujar_elemento(canvas, e, p, tg)
        if pp is not None:
            pluma = pp
    canvas.restore()
    return pluma


def dibujar_lapiz(canvas, pos, alfa, tg):
    if alfa <= 0.01 or pos is None:
        return
    x, y = pos
    canvas.save()
    canvas.translate(x + 2 * math.sin(tg * 23), y + 2 * math.cos(tg * 17))
    canvas.rotate(-58)
    A = int(255 * alfa)

    def poly(pts, color, a=A):
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        canvas.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*rgb(color), a)))
    # sombra
    canvas.save()
    canvas.translate(26, 34)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(55 * alfa)),
                    MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
    p = skia.Path()
    p.addRect(skia.Rect(40, -20, 520, 20))
    canvas.drawPath(p, sh)
    canvas.restore()
    poly([(0, 0), (18, -6), (18, 6)], "#2a2a2a")
    poly([(18, -6), (70, -20), (70, 20), (18, 6)], "#e8c597")
    poly([(70, -20), (430, -20), (430, 20), (70, 20)], "#f2b81f")
    poly([(70, -7), (430, -7), (430, 7), (70, 7)], "#f7c843")
    poly([(430, -21), (462, -21), (462, 21), (430, 21)], "#b9bcc2")
    poly([(462, -20), (505, -20), (512, -10), (512, 10), (505, 20), (462, 20)], "#ee8a9a")
    canvas.restore()


def dibujar_subtitulos(canvas, esc, tl):
    pal = esc.palabras
    idx = None
    for i, (w, a, z) in enumerate(pal):
        if a <= tl:
            idx = i
    if idx is None or tl > esc.dur_habla + 0.2:
        return
    # bloque actual: hasta 4 palabras o hasta signo de puntuación
    bloques, act = [], []
    for i, (w, a, z) in enumerate(pal):
        act.append(i)
        if len(act) >= 4 or w[-1] in ",.;:?!":
            bloques.append(act)
            act = []
    if act:
        bloques.append(act)
    bloque = next(b for b in bloques if idx in b)
    f_reg = skia.Font(typeface("Nunito-SemiBold.ttf"), 60)
    f_bold = skia.Font(typeface("Nunito-ExtraBold.ttf"), 66)
    sep = 18
    anchos = [f_bold.measureText(pal[i][0]) for i in bloque]
    lineas, act, ancho = [], [], 0
    for i, wd in zip(bloque, anchos):
        if act and ancho + wd > 900:
            lineas.append(act)
            act, ancho = [], 0
        act.append((i, wd))
        ancho += wd + sep
    lineas.append(act)
    y = 230 if len(lineas) == 1 else 195
    for ln in lineas:
        total = sum(wd for _, wd in ln) + sep * (len(ln) - 1)
        x = W / 2 - total / 2
        for i, wd in ln:
            if i > idx:
                break
            w = pal[i][0]
            if i == idx:
                hl = skia.Paint(AntiAlias=True, Color=skia.Color(255, 214, 10, 150))
                hl.setBlendMode(skia.BlendMode.kMultiply)
                prog = ease((tl - pal[i][1]) / 0.15)
                canvas.drawRoundRect(skia.Rect(x - 8, y - 52, x - 8 + (wd + 16) * prog, y + 14), 10, 10, hl)
                canvas.drawString(w, x, y, f_bold, skia.Paint(AntiAlias=True, Color=skia.Color(*rgb("#1d1d22"))))
            else:
                canvas.drawString(w, x, y, f_reg, skia.Paint(AntiAlias=True, Color=skia.Color(*rgb("#8d877c"))))
            x += wd + sep
        y += 82


# ====================================================================
# Audio: voz, rasgueo del lápiz, transiciones, música
# ====================================================================
def sonidos(escenas, dur_total, musica=True, lapiz=False):
    n = int(dur_total * SR) + SR
    pista = np.zeros(n, np.float32)
    rng = np.random.default_rng(11)
    bp = butter(4, [1800, 7500], btype="band", fs=SR, output="sos")
    bp_bajo = butter(2, [300, 1500], btype="band", fs=SR, output="sos")
    lp_mod = butter(2, 30, btype="low", fs=SR, output="sos")

    def rasgueo(t0, t1, intensidad, tipo):
        i0, i1 = int(t0 * SR), int(t1 * SR)
        m = i1 - i0
        if m < 40:
            return
        ruido = rng.normal(0, 1, m + 2000)
        agudo = sosfilt(bp, ruido)[2000:]
        grave = sosfilt(bp_bajo, ruido)[2000:] * 0.35
        tex = np.abs(sosfilt(lp_mod, rng.normal(0, 1, m + 2000))[2000:])
        tex = 0.55 + 0.45 * tex / (tex.max() + 1e-9)
        t = np.arange(m) / SR
        if tipo == "relleno":
            mod = 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 4.5 * t)) ** 0.6
        elif tipo == "texto":
            mod = 0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * t + rng.uniform(0, 3))) ** 0.8
        else:
            mod = 0.7 + 0.3 * np.sin(2 * np.pi * rng.uniform(2, 4) * t + rng.uniform(0, 6))
        env = np.minimum(1, np.minimum(t / 0.015, (t[-1] - t) / 0.03 + 1e-3))
        s = (agudo + grave) * tex * mod * env
        s = s / (np.abs(s).max() + 1e-9) * intensidad
        pista[i0:i1] += s.astype(np.float32)

    for esc in escenas:
        for e in esc.elementos:
            if not (lapiz and e.sonido):
                continue
            t0 = esc.ini + e.inicio
            if e.tipo == "texto":
                rasgueo(t0, t0 + e.dur, 0.10, "texto")
                continue
            vol = 0.14 if e.tipo == "relleno" else 0.12
            for s0, s1 in e.segs:
                a = t0 + s0 / e.L * e.dur
                b = t0 + s1 / e.L * e.dur
                rasgueo(a, b, vol, e.tipo)
        # deslizamiento de página
        if esc.ini > 0:
            m = int(0.4 * SR)
            i0 = int(esc.ini * SR)
            t = np.arange(m) / SR
            sw = sosfilt(butter(2, [400, 3000], btype="band", fs=SR, output="sos"), rng.normal(0, 1, m))
            sw *= np.sin(np.pi * t / t[-1]) ** 2
            pista[i0:i0 + m] += (sw / np.abs(sw).max() * 0.10).astype(np.float32)
        # voz
        i0 = int(esc.inicio_voz * SR)
        pista[i0:i0 + len(esc.voz)] += esc.voz * 1.0

    if musica:
        t = np.arange(n) / SR
        notas = [261.63, 329.63, 392.0, 329.63, 293.66, 349.23, 440.0, 349.23]
        mus = np.zeros(n, np.float32)
        paso = 0.5
        for j, tb in enumerate(np.arange(0, dur_total, paso)):
            f = notas[j % len(notas)] * (0.5 if (j // 16) % 2 else 1)
            i0 = int(tb * SR)
            m = min(int(0.9 * SR), n - i0)
            tt = np.arange(m) / SR
            nota = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 5)
            mus[i0:i0 + m] += nota.astype(np.float32)
        mus /= np.abs(mus).max() + 1e-9
        fade = np.minimum(1, np.minimum(t / 1.0, np.maximum(0, dur_total - t) / 1.5))
        pista += (mus * fade * 0.035).astype(np.float32)
    pista = pista[:int(dur_total * SR)]
    pista /= max(1.0, np.abs(pista).max() / 0.95)
    return pista


# ====================================================================
# Orquestación
# ====================================================================
def generar(escenas, salida, voz="em_alex", vel=1.0, kokoro_dir=None, miniatura_t=1.8):
    salida = Path(salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    print("1/3 Voz y tiempos…")
    dur_total = preparar(escenas, voz, vel, kokoro_dir)
    for i, esc in enumerate(escenas):
        if esc.continuar and i > 0:
            ant = escenas[i - 1]
            # se arrastra solo el dibujo base, no las etiquetas de cada paso
            esc.previos = ant.previos if ant.continuar else [e for e in ant.elementos if e.tipo != "texto"]
    audio = sonidos(escenas, dur_total)
    wav = salida.with_suffix(".wav")
    sf.write(wav, audio, SR)

    print(f"2/3 Dibujando {dur_total:.1f}s…")
    fondo = papel()
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    canvas = surf.getCanvas()
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(salida),
    ], stdin=subprocess.PIPE)
    buf = np.empty((H, W, 4), np.uint8)
    idx = 0
    lapiz_pos, lapiz_alfa, ultimo = None, 0.0, -9
    for f in range(int(dur_total * FPS)):
        tg = f / FPS
        while idx + 1 < len(escenas) and tg >= escenas[idx + 1].ini:
            idx += 1
        esc = escenas[idx]
        tl = tg - esc.ini
        canvas.drawImage(fondo, 0, 0)
        if idx > 0 and tl < TRANSICION and not esc.continuar:
            a = ease(tl / TRANSICION)
            dibujar_escena(canvas, escenas[idx - 1], tg, dx=-W * a, final=True)
            pluma = dibujar_escena(canvas, esc, tg, dx=W * (1 - a))
        else:
            pluma = dibujar_escena(canvas, esc, tg)
        if pluma is not None:
            lapiz_pos, ultimo = pluma, tg
        objetivo = 1.0 if tg - ultimo < 0.25 else 0.0
        lapiz_alfa += (objetivo - lapiz_alfa) * 0.35
        if not REALISTA:
            dibujar_lapiz(canvas, lapiz_pos, lapiz_alfa, tg)
        # franja superior limpia para que los subtítulos siempre se lean
        canvas.save()
        canvas.clipRect(skia.Rect(0, 0, W, 330))
        canvas.drawImage(fondo, 0, 0)
        canvas.restore()
        for k in range(12):
            y0 = 330 + k * 5
            canvas.save()
            canvas.clipRect(skia.Rect(0, y0, W, y0 + 5))
            canvas.drawImage(fondo, 0, 0, skia.SamplingOptions(),
                             skia.Paint(Alphaf=1 - (k + 1) / 13))
            canvas.restore()
        dibujar_subtitulos(canvas, esc, tl)
        surf.readPixels(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType), buf)
        ff.stdin.write(buf.tobytes())
        if abs(tg - miniatura_t) < 0.5 / FPS:
            skia.Image.fromarray(buf.copy(), colorType=skia.kRGBA_8888_ColorType).save(
                str(salida.with_name(salida.stem + "-miniatura.png")), skia.kPNG)
    ff.stdin.close()
    ff.wait()
    print(f"3/3 Listo: {salida} ({dur_total:.1f}s)")
    return dur_total
