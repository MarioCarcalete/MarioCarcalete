"""About card: each fact about me is a Docker container that starts on the home server."""
from __future__ import annotations

from .base import CW, Card, anim, logo


def sobre_mi(cfg: dict, theme: str, data: dict | None = None) -> str:
    rows = cfg["sobre_mi"]
    W, top, rh = 1280, 108, 50
    H = top + len(rows) * rh + 26
    label = "Sobre mí, como contenedores en mi servidor: " + "; ".join(
        f"{r['nombre']}: {r['texto']}" for r in rows) + "."
    k = Card(W, H, theme, label)
    c = k.c
    k.css = ["@keyframes st{0%{opacity:0}2%,4.5%{opacity:1}5.5%,100%{opacity:0}}"
             ".st{animation:st 12s linear infinite both}"
             "@media (prefers-reduced-motion:reduce){.st{display:none}}"]
    srv = cfg["servidor"]["nombre"]
    k.frame(f"{srv} / contenedores", f"{len(rows)} en marcha")
    k.add(logo("docker", 28 + len(f"{srv} / contenedores") * 15 * CW + 12, 24, 20, c["server"]))
    cols = (56, 262, 470, W - 172)
    for x, h in zip(cols, ("NOMBRE", "IMAGEN", "QUÉ HACE", "ESTADO")):
        k.add(k.text(x, 88, h, 12, c["faint"], 700))
    k.add(f'<line x1="28" y1="{top-6}" x2="{W-28}" y2="{top-6}" stroke="{c["stroke"]}"/>')
    for i, r in enumerate(rows):
        y = top + i * rh
        my = y + rh / 2
        d = 0.3 + i * 0.35
        col = c[r["color"]]
        row = (f'<rect x="28" y="{y+5}" width="{W-56}" height="{rh-10}" rx="10" fill="{c["node"]}" '
               f'stroke="{c["stroke"]}" stroke-opacity=".6"/>'
               f'<rect x="28" y="{y+15}" width="3" height="{rh-30}" rx="1.5" fill="{col}"/>'
               f'<rect x="40" y="{my-6}" width="12" height="12" rx="3" fill="{col}"/>'
               + k.text(cols[0] + 6, my + 5.5, r["nombre"], 16, weight=700)
               + k.text(cols[1], my + 5, r["imagen"], 14, c["dim"])
               + k.text(cols[2], my + 5.5, r["texto"], 15))
        k.add(f'<g{anim("a", d)}>{row}</g>')
        px = cols[3]
        k.add(f'<g class="st" style="animation-delay:{d:.2f}s"><rect x="{px}" y="{my-13}" width="118" height="26" '
              f'rx="13" fill="{c["yellow"]}" fill-opacity=".14"/>'
              + k.text(px + 59, my + 5, "arrancando", 13, c["yellow"], 700, "middle") + "</g>")
        k.add(f'<g{anim("p", d + 0.7)}><rect x="{px}" y="{my-13}" width="118" height="26" rx="13" '
              f'fill="{c["green"]}" fill-opacity=".14"/>'
              f'<circle cx="{px+18}" cy="{my}" r="4" fill="{c["green"]}"/>'
              + k.text(px + 66, my + 5, "en marcha", 13, c["green"], 700, "middle") + "</g>")
    return k.svg()
