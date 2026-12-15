"""Interests card: what I do away from the code, as background jobs on the home server."""
from __future__ import annotations

from .base import CW, Card, anim


def _icon(kind: str, cx: float, cy: float, col: str) -> str:
    st = f'fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    x, y = cx - 12, cy - 12
    if kind == "cinturon":  # a tied belt
        return (f'<path d="M{x} {y+7}h24v6h-24z" {st}/><rect x="{cx-4}" y="{y+5}" width="8" height="10" rx="2" '
                f'fill="{col}"/><path d="M{cx-2} {y+15}l-4 9M{cx+2} {y+15}l4 9" {st}/>')
    if kind == "maletin":
        return (f'<rect x="{x+1}" y="{y+7}" width="22" height="15" rx="3" {st}/>'
                f'<path d="M{x+8} {y+7}v-3a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v3M{x+1} {y+13}h22" {st}/>')
    if kind == "carro":
        return (f'<path d="M{x} {y+3}h4l3 13h13l3-9h-17" {st}/>'
                f'<circle cx="{x+9}" cy="{y+21}" r="1.8" fill="{col}"/><circle cx="{x+18}" cy="{y+21}" r="1.8" '
                f'fill="{col}"/>')
    if kind == "ciclo":
        return (f'<path d="M{x+3} {y+11}a9 9 0 0 1 16-5l2 2M{x+21} {y+13}a9 9 0 0 1-16 5l-2-2" {st}/>'
                f'<path d="M{x+21} {y+3}v5h-5M{x+3} {y+21}v-5h5" {st}/>')
    if kind == "video":
        return (f'<rect x="{x}" y="{y+3}" width="20" height="16" rx="4" {st}/>'
                f'<path d="M{x+8} {y+7.5}l6 3.5l-6 3.5z" fill="{col}"/>'
                f'<path d="M{x+21} {y-1}l1 2.5l2.5 1l-2.5 1l-1 2.5l-1-2.5l-2.5-1l2.5-1z" fill="{col}"/>')
    return ""


def gustos(cfg: dict, theme: str, data: dict | None = None) -> str:
    items = cfg["gustos"]
    W, H = 1280, 272
    label = "Fuera del código: " + "; ".join(
        f"{g['titulo']} ({' '.join(g['texto'])}, {g['estado']})" for g in items) + "."
    k = Card(W, H, theme, label)
    c = k.c
    k.css = [".spin{transform-box:fill-box;transform-origin:center;animation:spin 1.6s linear infinite}"
             "@keyframes spin{to{transform:rotate(360deg)}}"]
    srv = cfg["servidor"]["nombre"]
    k.frame(f"{srv} / procesos en segundo plano · fuera del código", f"{len(items)} activos")
    n, gap, top = len(items), 16, 72
    gw = (W - 56 - gap * (n - 1)) / n
    gh = H - top - 26
    for i, g in enumerate(items):
        x = 28 + i * (gw + gap)
        col = c[g["color"]]
        d0 = 0.3 + i * 0.3
        body = (f'<rect x="{x:.1f}" y="{top}" width="{gw:.1f}" height="{gh}" rx="14" fill="{c["node"]}" '
                f'stroke="{c["stroke"]}" stroke-width="1.2"/>'
                f'<rect x="{x+16:.1f}" y="{top+gh-4}" width="{gw-32:.1f}" height="4" rx="2" fill="{col}" '
                f'fill-opacity=".7"/>'
                f'<rect x="{x+18:.1f}" y="{top+20}" width="48" height="48" rx="13" fill="{col}" fill-opacity=".14"/>'
                + _icon(g["icono"], x + 42, top + 44, col)
                + k.text(x + 18, top + 100, g["titulo"], 17, weight=700))
        for li, line in enumerate(g["texto"]):
            body += k.text(x + 18, top + 126 + li * 20, line, 14, c["dim"])
        k.add(f'<g{anim("a", d0)}>{body}</g>')
        # status pill; ongoing things get a spinner
        s = g["estado"]
        pw = len(s) * 12 * CW + 36
        py = top + 30
        px = x + gw - 16 - pw
        spin = (f'<circle class="spin" cx="{px+14}" cy="{py+12}" r="5" fill="none" stroke="{col}" '
                f'stroke-width="2" stroke-dasharray="20 12" stroke-linecap="round"/>')
        k.add(f'<g{anim("p", d0 + 0.4)}><rect x="{px:.1f}" y="{py}" width="{pw:.1f}" height="24" rx="12" '
              f'fill="{col}" fill-opacity=".14"/>{spin}'
              + k.text(px + 26, py + 16.5, s, 12, col, 700) + "</g>")
    return k.svg()
