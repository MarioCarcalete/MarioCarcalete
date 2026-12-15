#!/usr/bin/env python3
"""Draws the animated profile cards into cards/perfil/, in light and dark.

Run `pip install fonttools brotli` once, then `python scripts/render_cards.py`.
Edit perfil/config.json to change the texts. The real numbers come from
scripts/fetch_github.py; without them the cards say "datos de ejemplo".
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tarjetas.base import ROOT  # noqa: E402
from tarjetas.cabecera import cabecera  # noqa: E402
from tarjetas.datos import cargar  # noqa: E402
from tarjetas.gustos import gustos  # noqa: E402
from tarjetas.numeros import actividad, estadisticas, lenguajes  # noqa: E402
from tarjetas.resto import enlace, pie, proyecto, stack  # noqa: E402
from tarjetas.sobre_mi import sobre_mi  # noqa: E402

OUT = ROOT / "cards" / "perfil"


def main():
    cfg = json.loads((ROOT / "perfil" / "config.json").read_text(encoding="utf-8"))
    data = cargar()
    if data["muestra"]:
        print("No hay perfil/datos/github.json: uso datos de ejemplo.")
    OUT.mkdir(parents=True, exist_ok=True)
    cards = {
        "cabecera": lambda t: cabecera(cfg, t, data),
        "sobre-mi": lambda t: sobre_mi(cfg, t, data),
        "estadisticas": lambda t: estadisticas(cfg, t, data),
        "lenguajes": lambda t: lenguajes(cfg, t, data),
        "actividad": lambda t: actividad(cfg, t, data),
        "stack": lambda t: stack(cfg, t, data),
        "gustos": lambda t: gustos(cfg, t, data),
        "pie": lambda t: pie(cfg, t, data),
    }
    for i, p in enumerate(cfg["proyectos"]):
        cards[f"proyecto-{i+1}"] = lambda t, p=p, i=i: proyecto(p, t, i)
    for i, e in enumerate(cfg["enlaces"]):
        cards[f"enlace-{e['id']}"] = lambda t, e=e, i=i: enlace(e, t, i)
    for name, fn in cards.items():
        for theme in ("oscuro", "claro"):
            (OUT / f"{name}-{theme}.svg").write_text(fn(theme), encoding="utf-8")
    print(f"{len(cards) * 2} tarjetas en cards/perfil/")


if __name__ == "__main__":
    main()
