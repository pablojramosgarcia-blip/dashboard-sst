#!/usr/bin/env python3
"""Genera un YouTube Short vertical (1080x1920) a partir de un guion JSON.

Uso:
    python generar_short.py guiones/001-errores-mortales.json

Necesita: ffmpeg, Pillow, numpy, soundfile, kokoro-onnx y los modelos de voz
(kokoro-v1.0.onnx y voices-v1.0.bin) en la carpeta indicada por KOKORO_DIR.
"""
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
SR = 24000
PAUSA = 0.35  # segundos de silencio entre escenas
AQUI = Path(__file__).resolve().parent
FUENTE_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FUENTE_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
AMARILLO = (255, 214, 10)
BLANCO = (255, 255, 255)


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ease_out_back(x):
    x = max(0.0, min(1.0, x))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def fuente(tam, bold=True):
    return ImageFont.truetype(FUENTE_BOLD if bold else FUENTE_REG, tam)


# ---------------------------------------------------------------- audio
def sintetizar(guion, kokoro_dir):
    from kokoro_onnx import Kokoro

    k = Kokoro(str(kokoro_dir / "kokoro-v1.0.onnx"), str(kokoro_dir / "voices-v1.0.bin"))
    pistas, duraciones = [], []
    for esc in guion["escenas"]:
        muestras, sr = k.create(esc["texto"], voice=guion.get("voz", "em_alex"),
                                speed=guion.get("velocidad", 1.0), lang="es")
        assert sr == SR
        muestras = np.concatenate([muestras, np.zeros(int(PAUSA * SR), dtype=muestras.dtype)])
        pistas.append(muestras)
        duraciones.append(len(muestras) / SR)
    voz = np.concatenate(pistas).astype(np.float32)
    return voz, duraciones


def musica_fondo(n):
    """Pad ambiental suave generado por código (sin derechos de autor)."""
    t = np.arange(n) / SR
    acordes = [(220.0, 277.18, 329.63), (196.0, 246.94, 293.66),
               (174.61, 220.0, 261.63), (196.0, 246.94, 311.13)]
    dur_acorde = 4.0
    out = np.zeros(n, dtype=np.float32)
    for i, acorde in enumerate(acordes * int(math.ceil(n / SR / dur_acorde / 4) + 1)):
        ini = int(i * dur_acorde * SR)
        if ini >= n:
            break
        fin = min(n, ini + int((dur_acorde + 1.0) * SR))
        tt = t[ini:fin] - t[ini]
        env = np.minimum(1, tt / 1.0) * np.minimum(1, (tt[-1] - tt + 1e-3) / 1.0)
        seg = sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt) for f in acorde)
        out[ini:fin] += (seg * env).astype(np.float32)
    # pulso suave de bombo cada 0.5 s
    for b in np.arange(0, n / SR, 0.5):
        i0 = int(b * SR)
        tt = np.arange(min(int(0.25 * SR), n - i0)) / SR
        out[i0:i0 + len(tt)] += 2.5 * np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
    out /= np.abs(out).max() + 1e-9
    fade = np.minimum(1, np.minimum(t / 1.5, (t[-1] - t) / 1.5))
    return out * fade * 0.07


# ---------------------------------------------------------------- texto
def envolver(draw, texto, fnt, ancho_max):
    palabras, lineas, actual = texto.split(), [], ""
    for p in palabras:
        prueba = (actual + " " + p).strip()
        if draw.textlength(prueba, font=fnt) <= ancho_max:
            actual = prueba
        else:
            lineas.append(actual)
            actual = p
    if actual:
        lineas.append(actual)
    return lineas


def tiempos_palabras(texto, dur_habla):
    """Reparte la duración entre palabras según su longitud (+ peso por pausas)."""
    palabras = texto.split()
    pesos = []
    for p in palabras:
        w = len(re.sub(r"[^\wáéíóúñü]", "", p, flags=re.I)) + 2
        if p[-1] in ".?!":
            w += 6
        elif p[-1] in ",;:":
            w += 3
        pesos.append(w)
    total = sum(pesos)
    t, out = 0.0, []
    for p, w in zip(palabras, pesos):
        d = dur_habla * w / total
        out.append((p, t, t + d))
        t += d
    return out


def trocear(palabras, max_pal=3):
    """Agrupa palabras en bloques cortos de subtítulo, cortando en signos de puntuación."""
    bloques, actual = [], []
    for item in palabras:
        actual.append(item)
        if len(actual) >= max_pal or item[0][-1] in ".?!,":
            bloques.append(actual)
            actual = []
    if actual:
        bloques.append(actual)
    return bloques


# ---------------------------------------------------------------- gráficos
def fondo_base():
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(0, 1, W)[None, :]
    a = np.array([11, 19, 43], dtype=np.float32)
    b = np.array([28, 37, 65], dtype=np.float32)
    mezcla = (0.6 * y + 0.4 * x)[..., None]
    img = (a * (1 - mezcla) + b * mezcla)
    # viñeta
    d = np.sqrt((x - 0.5) ** 2 + (y - 0.45) ** 2)[..., None]
    img *= (1 - 0.45 * np.clip(d, 0, 1))
    return Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB")


def franjas(color, alto=46):
    """Banda de seguridad diagonal amarilla/negra."""
    img = Image.new("RGB", (W + 200, alto), (20, 20, 20))
    d = ImageDraw.Draw(img)
    for x0 in range(-alto, W + 200, 70):
        d.polygon([(x0, alto), (x0 + 35, alto), (x0 + 35 + alto, 0), (x0 + alto, 0)], fill=color)
    return img


def icono_alerta(color, etiqueta, tam=520):
    """Triángulo de advertencia con número, dibujado a 2x y reducido (antialias)."""
    s = tam * 2
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = 40
    tri = [(s / 2, pad + 30), (s - pad, s - pad - 60), (pad, s - pad - 60)]
    d.polygon(tri, fill=color)
    # esquinas redondeadas
    for vx, vy in tri:
        d.ellipse([vx - 35, vy - 35, vx + 35, vy + 35], fill=color)
    d.line(tri + [tri[0]], fill=color, width=70)
    inner = [(s / 2, pad + 210), (s - pad - 150, s - pad - 135), (pad + 150, s - pad - 135)]
    d.polygon(inner, fill=(15, 20, 40))
    fnt = fuente(int(s * (0.36 if len(etiqueta) == 1 else 0.24)))
    bb = d.textbbox((0, 0), etiqueta, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((s / 2 - tw / 2 - bb[0], s * 0.60 - th / 2 - bb[1]), etiqueta, font=fnt, fill=color)
    img = img.resize((tam, tam), Image.LANCZOS)
    sombra = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sombra.paste((0, 0, 0, 150), mask=img.split()[3])
    sombra = sombra.filter(ImageFilter.GaussianBlur(18))
    return img, sombra


class Escena:
    def __init__(self, datos, ini, dur, dur_habla):
        self.d = datos
        self.ini, self.dur = ini, dur
        self.color = hex2rgb(datos["color"])
        etiqueta = str(datos["numero"]) if "numero" in datos else "!"
        self.icono, self.sombra = icono_alerta(self.color, etiqueta)
        self.bloques = trocear(tiempos_palabras(datos["texto"], dur_habla))


def render_frame(t_global, escena, dur_total, base, banda, canal):
    t = t_global - escena.ini
    img = base.copy()
    d = ImageDraw.Draw(img, "RGBA")
    c = escena.color

    # resplandor del color de la escena detrás del icono
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    r = 430 + 20 * math.sin(t * 2.2)
    gd.ellipse([W / 2 - r, 640 - r, W / 2 + r, 640 + r], fill=c + (60,))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(glow, (0, 0), glow)

    # bandas de seguridad arriba y abajo (desplazándose)
    desp = int((t_global * 60) % 70)
    img.paste(banda.crop((desp, 0, desp + W, banda.height)), (0, 0))
    img.paste(banda.crop((70 - desp, 0, 70 - desp + W, banda.height)), (0, H - banda.height))

    # barra de progreso
    d.rectangle([0, 46, W, 58], fill=(255, 255, 255, 40))
    d.rectangle([0, 46, int(W * t_global / dur_total), 58], fill=AMARILLO)

    # marca del canal
    f_canal = fuente(38)
    tw = d.textlength(canal, font=f_canal)
    d.rounded_rectangle([W / 2 - tw / 2 - 30, 100, W / 2 + tw / 2 + 30, 168], 34,
                        fill=(255, 255, 255, 28), outline=(255, 255, 255, 70), width=2)
    d.text((W / 2 - tw / 2, 112), canal, font=f_canal, fill=BLANCO)

    # icono con animación pop + flotación
    esc = 0.15 + 0.85 * ease_out_back(t / 0.45)
    flot = 12 * math.sin(t * 2.6)
    tam = max(1, int(escena.icono.width * esc))
    ic = escena.icono.resize((tam, tam), Image.BILINEAR)
    sb = escena.sombra.resize((tam, tam), Image.BILINEAR)
    cx, cy = W // 2, int(640 + flot)
    img.paste(sb, (cx - tam // 2 + 10, cy - tam // 2 + 24), sb)
    img.paste(ic, (cx - tam // 2, cy - tam // 2), ic)

    # titular con entrada deslizante
    d = ImageDraw.Draw(img, "RGBA")
    f_tit = fuente(76)
    lineas = envolver(d, escena.d["titular"], f_tit, 900)
    alfa = ease_out((t - 0.2) / 0.4)
    dy = int(60 * (1 - alfa))
    y = 970 + dy
    for ln in lineas:
        lw = d.textlength(ln, font=f_tit)
        d.rounded_rectangle([W / 2 - lw / 2 - 26, y - 8, W / 2 + lw / 2 + 26, y + 92], 18,
                            fill=c + (int(235 * alfa),))
        d.text((W / 2 - lw / 2 + 4, y + 4), ln, font=f_tit, fill=(0, 0, 0, int(90 * alfa)))
        d.text((W / 2 - lw / 2, y), ln, font=f_tit, fill=(255, 255, 255, int(255 * alfa)))
        y += 108

    # subtítulos palabra a palabra
    bloque = None
    for b in escena.bloques:
        if b[0][1] <= t < b[-1][2] + 0.05:
            bloque = b
            break
    if bloque:
        f_sub = fuente(84)
        f_sub_big = fuente(94)
        sep = 24
        anchos = []
        for p, a, z in bloque:
            activa = a <= t < z
            anchos.append(d.textlength(p, font=f_sub_big if activa else f_sub))
        total = sum(anchos) + sep * (len(bloque) - 1)
        lineas_sub = [list(range(len(bloque)))]
        if total > 980:  # partir en dos líneas
            mitad = max(1, len(bloque) // 2)
            lineas_sub = [list(range(mitad)), list(range(mitad, len(bloque)))]
        y0 = 1480
        for li in lineas_sub:
            ancho_l = sum(anchos[i] for i in li) + sep * (len(li) - 1)
            x = W / 2 - ancho_l / 2
            for i in li:
                p, a, z = bloque[i]
                activa = a <= t < z
                fnt = f_sub_big if activa else f_sub
                col = AMARILLO if activa else BLANCO
                yy = y0 - (8 if activa else 0)
                d.text((x, yy), p, font=fnt, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
                x += anchos[i] + sep
            y0 += 120

    # destello de transición al inicio de cada escena
    if t < 0.18 and escena.ini > 0:
        a = int(200 * (1 - t / 0.18))
        flash = Image.new("RGBA", (W, H), c + (a,))
        img.paste(flash, (0, 0), flash)
    return img


def main():
    ruta = Path(sys.argv[1])
    guion = json.loads(ruta.read_text(encoding="utf-8"))
    kokoro_dir = Path(os.environ.get("KOKORO_DIR", AQUI / "modelos"))
    salida = AQUI / "salida"
    salida.mkdir(exist_ok=True)
    slug = guion["slug"]

    print("1/3 Sintetizando voz…")
    voz, duraciones = sintetizar(guion, kokoro_dir)
    mus = musica_fondo(len(voz))
    mezcla = voz + mus
    mezcla /= max(1.0, np.abs(mezcla).max() / 0.95)
    wav = salida / f"{slug}.wav"
    sf.write(wav, mezcla, SR)
    dur_total = len(voz) / SR

    escenas, t0 = [], 0.0
    for datos, dur in zip(guion["escenas"], duraciones):
        escenas.append(Escena(datos, t0, dur, dur - PAUSA))
        t0 += dur

    print(f"2/3 Renderizando {dur_total:.1f}s de vídeo…")
    base = fondo_base()
    banda = franjas(AMARILLO)
    canal = guion.get("canal", "")
    mp4 = salida / f"{slug}.mp4"
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(wav),
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(mp4),
    ], stdin=subprocess.PIPE)
    n = int(dur_total * FPS)
    idx = 0
    for f in range(n):
        tg = f / FPS
        while idx + 1 < len(escenas) and tg >= escenas[idx + 1].ini:
            idx += 1
        frame = render_frame(tg, escenas[idx], dur_total, base, banda, canal)
        ff.stdin.write(frame.tobytes())
        if f == int(1.6 * FPS):
            frame.save(salida / f"{slug}-miniatura.png")
    ff.stdin.close()
    ff.wait()

    print("3/3 Guardando metadatos…")
    (salida / f"{slug}.youtube.json").write_text(
        json.dumps(guion["youtube"], ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Listo: {mp4} ({dur_total:.1f}s)")


if __name__ == "__main__":
    main()
