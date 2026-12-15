"""Stack, project, link and footer cards."""
from __future__ import annotations

import textwrap

from .base import CW, Card, anim, fecha, logo


def _tool_icon(k: Card, slug, x, y, col):
    """A Simple Icons logo, or a small database glyph when there is none."""
    st = f'fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    if slug == "@doc":  # a scanned page
        return (f'<path d="M{x+3} {y}h8l5 5v13h-13z M{x+11} {y}v5h5" {st}/>'
                f'<path d="M{x+6} {y+10}h7M{x+6} {y+14}h5" {st}/>')
    if slug == "@api":  # curly braces
        return (f'<path d="M{x+6} {y+1}c-2 0-3 1-3 3v3c0 1.5-1 2-2 2c1 0 2 .5 2 2v3c0 2 1 3 3 3'
                f'M{x+12} {y+1}c2 0 3 1 3 3v3c0 1.5 1 2 2 2c-1 0-2 .5-2 2v3c0 2-1 3-3 3" {st}/>')
    if slug:
        return logo(slug, x, y, 18, col)
    return (f'<ellipse cx="{x+9}" cy="{y+4}" rx="7" ry="3" {st}/>'
            f'<path d="M{x+2} {y+4}v10c0 1.7 3.1 3 7 3s7-1.3 7-3v-10M{x+2} {y+9}c0 1.7 3.1 3 7 3s7-1.3 7-3" {st}/>')


def stack(cfg: dict, theme: str, data: dict | None = None) -> str:
    groups = cfg["stack"]
    W = 1280
    rows = max(len(g["items"]) for g in groups)
    top, ih = 76, 38
    H = top + 58 + rows * ih + 48
    label = "Mi stack: " + "; ".join(f"{g['grupo']}: " + ", ".join(i[0] for i in g["items"]) for g in groups) + "."
    k = Card(W, H, theme, label)
    c = k.c
    k.css = ["@keyframes wd{0%{stroke-dashoffset:100;stroke-dasharray:100}"
             "8%,88%{stroke-dashoffset:0;stroke-dasharray:100;opacity:1}94%,100%{opacity:0}}"
             ".wd{animation:wd 12s cubic-bezier(.4,0,.2,1) infinite both}"]
    k.frame("stack · nodos instalados")
    n = len(groups)
    gap = 24
    gw = (W - 56 - gap * (n - 1)) / n
    gh = H - top - 26
    for gi, g in enumerate(groups):
        x = 28 + gi * (gw + gap)
        col = c[g["color"]]
        d0 = 0.2 + gi * 0.55
        if gi:
            xa = x - gap
            y = top + 29
            k.add(f'<path d="M{xa} {y}H{x}" stroke="{c["stroke"]}" stroke-width="2"/>'
                  f'<path{anim("wd", d0 - 0.2)} d="M{xa} {y}H{x}" pathLength="100" stroke="{col}" '
                  f'stroke-width="2.4"/>')
        k.add(f'<g{anim("a", d0)}><rect x="{x:.1f}" y="{top}" width="{gw:.1f}" height="{gh}" rx="14" '
              f'fill="{c["node"]}" stroke="{c["stroke"]}" stroke-width="1.2"/>'
              f'<rect x="{x:.1f}" y="{top}" width="{gw:.1f}" height="58" rx="14" fill="{col}" fill-opacity=".1"/>'
              f'<rect x="{x+18:.1f}" y="{top+24}" width="10" height="10" rx="3" fill="{col}"/>'
              + k.text(x + 38, top + 34, g["grupo"], 16, weight=700)
              + k.text(x + gw - 18, top + 34, str(len(g["items"])), 14, col, 700, "end") + "</g>")
        for ii, (name, slug) in enumerate(g["items"]):
            y = top + 58 + 12 + ii * ih
            d1 = d0 + 0.25 + ii * 0.12
            k.add(f'<g{anim("a", d1)}>'
                  f'<rect x="{x+14:.1f}" y="{y}" width="30" height="30" rx="8" fill="{col}" fill-opacity=".12"/>'
                  + _tool_icon(k, slug, x + 20, y + 6, col)
                  + k.text(x + 54, y + 20.5, name, 14) + "</g>")
    return k.svg()


def proyecto(p: dict, theme: str, idx: int) -> str:
    W, H = 630, 200
    label = f"Proyecto {p['nombre']}: {p['texto']} Tecnologías: {', '.join(p['tags'])}."
    k = Card(W, H, theme, label)
    c = k.c
    col = c[p["color"]]
    d0 = 0.2 + idx * 0.35
    k.frame()
    k.add(f'<rect x="1" y="28" width="3" height="{H-56}" rx="1.5" fill="{col}"/>')
    k.add(f'<g{anim("p", d0)}><rect x="28" y="26" width="44" height="44" rx="12" fill="{col}" '
          f'fill-opacity=".14"/>' + logo(p["icono"], 38, 36, 24, col) + "</g>")
    k.add(k.text(88, 55, p["nombre"], 22, weight=700, cls="a", delay=d0 + 0.1))
    k.add(k.text(W - 28, 54, "abrir ↗", 14, col, 700, "end", cls="a", delay=d0 + 0.2))
    for li, line in enumerate(textwrap.wrap(p["texto"], 62)[:3]):
        k.add(k.text(28, 100 + li * 22, line, 14, c["dim"], cls="a", delay=d0 + 0.3 + li * 0.1))
    x = 28
    for ti, t in enumerate(p["tags"]):
        w = len(t) * 13 * CW + 22
        k.add(f'<g{anim("p", d0 + 0.6 + ti * 0.1)}><rect x="{x:.1f}" y="{H-50}" width="{w:.1f}" height="26" '
              f'rx="7" fill="{c["node2"]}" stroke="{c["stroke"]}"/>'
              + k.text(x + w / 2, H - 32.5, t, 13, c["text"], 400, "middle") + "</g>")
        x += w + 8
    return k.svg()


def enlace(e: dict, theme: str, idx: int) -> str:
    W, H = 410, 96
    k = Card(W, H, theme, f"{e['titulo']}: {e['sub']}")
    c = k.c
    col = c[e["color"]]
    d0 = 0.2 + idx * 0.25
    k.frame()
    k.add(f'<g{anim("p", d0)}><rect x="22" y="24" width="48" height="48" rx="13" fill="{col}" '
          f'fill-opacity=".14"/>')
    if e.get("icono"):
        k.add(logo(e["icono"], 34, 36, 24, col))
    else:  # LinkedIn is not in Simple Icons any more: draw the "in" by hand
        k.add(f'<rect x="34" y="36" width="24" height="24" rx="5" fill="{col}"/>'
              f'<rect x="38.5" y="46" width="3.6" height="10" fill="{c["on_accent"]}"/>'
              f'<circle cx="40.3" cy="41.6" r="2.1" fill="{c["on_accent"]}"/>'
              f'<path d="M45 46h3.4v1.5c.6-1 1.8-1.8 3.4-1.8c2.6 0 3.4 1.6 3.4 4.2V56h-3.6v-5.4'
              f'c0-1.3-.4-2.1-1.5-2.1s-1.6.8-1.6 2.1V56H45z" fill="{c["on_accent"]}"/>')
    k.add("</g>")
    k.add(k.text(86, 44, e["titulo"], 17, weight=700, cls="a", delay=d0 + 0.1))
    k.add(k.text(86, 66, e["sub"], 13, c["dim"], cls="a", delay=d0 + 0.15))
    k.add(k.text(W - 24, 55, "↗", 20, col, 700, "end", cls="a", delay=d0 + 0.2))
    return k.svg()


def pie(cfg: dict, theme: str, data: dict) -> str:
    W, H = 1280, 112
    srv = cfg["servidor"]["nombre"]
    k = Card(W, H, theme, f"Ejecución completada en {srv}. Gracias por pasar por mi perfil.")
    c = k.c
    k.frame()
    k.add(k.text(28, 48, "▶ perfil.workflow", 15, c["dim"], 700, cls="a", delay=0.1))
    n, sq, gap = 46, 12, 4
    x0 = 28
    for i in range(n):
        k.add(f'<rect x="{x0 + i*(sq+gap)}" y="66" width="{sq}" height="{sq}" rx="3" '
              f'fill="{c["green"]}"{anim("p", 0.4 + i * 0.045)}/>')
    xr = x0 + n * (sq + gap) + 24
    k.add(k.text(xr, 77, "100%", 14, c["green"], 700, cls="a", delay=2.6))
    k.add(k.text(W - 28, 48, "✓ ejecución completada", 17, c["green"], 700, "end", cls="a", delay=2.7))
    k.add(k.text(W - 28, 77, f"gracias por pasar · actualizado {fecha(data['actualizado'])} en {srv}", 13,
                 c["faint"], 400, "end", cls="a", delay=2.9))
    return k.svg()
