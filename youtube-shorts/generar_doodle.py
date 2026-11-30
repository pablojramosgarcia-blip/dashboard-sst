#!/usr/bin/env python3
"""Genera un vídeo estilo dibujo a mano.

Uso:  python generar_doodle.py microondas
(carga videos/microondas.py; los modelos de voz van en KOKORO_DIR o ./modelos)
"""
import importlib
import json
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import doodle  # noqa: E402

nombre = sys.argv[1]
mod = importlib.import_module(f"videos.{nombre}")
doodle.REALISTA = getattr(mod, "REALISTA", False)
salida = AQUI / "salida" / f"{mod.SLUG}.mp4"
kokoro = Path(os.environ.get("KOKORO_DIR", AQUI / "modelos"))
doodle.generar(mod.escenas(), salida, voz=mod.VOZ, vel=mod.VELOCIDAD, kokoro_dir=kokoro)
salida.with_suffix(".youtube.json").write_text(json.dumps(mod.YOUTUBE, ensure_ascii=False, indent=2), encoding="utf-8")
