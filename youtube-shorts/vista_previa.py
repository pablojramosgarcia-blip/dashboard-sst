#!/usr/bin/env python3
"""Vista previa rápida (sin voz): último fotograma de cada escena en una cuadrícula PNG.
Uso: python vista_previa.py microondas3d [salida.png]"""
import importlib
import sys
from pathlib import Path

import numpy as np
import skia

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import doodle  # noqa: E402

mod = importlib.import_module(f"videos.{sys.argv[1]}")
doodle.REALISTA = getattr(mod, "REALISTA", False)
salida = sys.argv[2] if len(sys.argv) > 2 else str(AQUI / "salida" / f"{mod.SLUG}-previa.png")
escenas = mod.escenas()
rng = np.random.default_rng(7)
fondo = doodle.papel()
cuadros = []
for esc in escenas:
    for e in esc.elementos:
        doodle.preparar_elemento(e, rng)
        e.inicio, e.dur = 0.0, 1.0
        if e.anim:
            e.anim = dict(e.anim, t0=1e9)
    esc.ini, esc.dur = 0.0, 2.0
    i = escenas.index(esc)
    if esc.continuar and i > 0:
        ant = escenas[i - 1]
        esc.previos = ant.previos if ant.continuar else [e for e in ant.elementos if e.tipo != "texto"]
    esc.cam = [(0.0, 540, 1000, 1.0)]
    surf = skia.Surface(doodle.W, doodle.H)
    c = surf.getCanvas()
    c.drawImage(fondo, 0, 0)
    doodle.dibujar_escena(c, esc, 5.0)
    img = surf.makeImageSnapshot().resize(360, 640)
    cuadros.append(img)
cols = 5
filas = (len(cuadros) + cols - 1) // cols
surf = skia.Surface(360 * cols, 640 * filas)
c = surf.getCanvas()
c.clear(skia.ColorWHITE)
for i, img in enumerate(cuadros):
    c.drawImage(img, 360 * (i % cols), 640 * (i // cols))
surf.makeImageSnapshot().save(salida, skia.kPNG)
print(salida)
