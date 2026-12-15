"""Stats, languages and activity cards, drawn from the real GitHub numbers."""
from __future__ import annotations

import math
from datetime import date

from .base import CW, Card, anim, fecha, muestra, num


def estadisticas(cfg: dict, theme: str, data: dict) -> str:
    W, H = 630, 340
    rows = [("contribuciones", data["contribuciones"], "green"),
            ("commits", data["commits"], "kotlin"),
            ("pull requests", data["prs"], "java"),
            ("repos públicos", data["repos"], "server"),
            ("días activos", data["activos"], "ai")]
    label = "Mis números del último año en GitHub: " + ", ".join(f"{n} {t}" for t, n, _ in rows) + "."
    if data["muestra"]:
        label += " (Datos de ejemplo.)"
    k = Card(W, H, theme, label)
    c = k.c
    k.frame("ejecución · último año")
    if data["muestra"]:
        k.add(muestra(k, W - 28, 22))
    top, rh = 72, 46
    cols, sq, gap = 18, 13, 4
    bx = 226
    mx = max(n for _, n, _ in rows) or 1
    for i, (t, n, col) in enumerate(rows):
        y = top + i * rh
        d0 = 0.3 + i * 0.25
        k.add(k.text(28, y + 19, t, 14, c["dim"], cls="a", delay=d0))
        # log scale, so small numbers still show
        filled = 0 if n <= 0 else max(1, round(cols * math.log1p(n) / math.log1p(mx)))
        for j in range(cols):
            x = bx + j * (sq + gap)
            on = j < filled
            k.add(f'<rect x="{x}" y="{y+7}" width="{sq}" height="{sq}" rx="3" '
                  f'fill="{c[col] if on else c["node2"]}"'
                  + (anim("p", d0 + 0.1 + j * 0.04) if on else "") + "/>")
        k.add(k.text(W - 28, y + 20, num(n), 18, c["text"], 700, "end", cls="a", delay=d0 + 0.2))
    k.add(k.text(28, H - 22, f"actualizado {fecha(data['actualizado'])} · escala logarítmica", 12,
                 c["faint"]))
    return k.svg()


def lenguajes(cfg: dict, theme: str, data: dict) -> str:
    W, H = 630, 340
    langs = data["lenguajes"]
    total = sum(l["bytes"] for l in langs) or 1
    top = langs[:5]
    rest = total - sum(l["bytes"] for l in top)
    items = [(l["nombre"], l["bytes"] / total * 100, l.get("color") or "#8a909c") for l in top]
    if rest > 0:
        items.append(("Otros", rest / total * 100, None))
    label = "Lenguajes de mis repos: " + ", ".join(f"{n} {p:.1f}%" for n, p, _ in items) + "."
    if data["muestra"]:
        label += " (Datos de ejemplo.)"
    k = Card(W, H, theme, label)
    c = k.c
    k.frame("disco · lenguajes")
    if data["muestra"]:
        k.add(muestra(k, W - 28, 22))
    # 100 segments around a ring: each one is 1% of my code
    seg_cols = []
    for n, p, col in items:
        seg_cols += [col or c["faint"]] * round(p)
    seg_cols = (seg_cols + [seg_cols[-1] if seg_cols else c["faint"]] * 100)[:100]
    cx, cy, r = 160, 196, 96
    for i, col in enumerate(seg_cols):
        a0 = math.radians(-90 + i * 3.6 + 0.5)
        a1 = math.radians(-90 + (i + 1) * 3.6 - 0.5)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        k.add(f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{col}" stroke-width="26" '
              f'fill="none"{anim("a", 0.3 + i * 0.022)}/>')
    if items:
        k.add(k.text(cx, cy - 4, f"{items[0][1]:.0f}%", 30, c["text"], 700, "middle", cls="a", delay=2.4))
        k.add(k.text(cx, cy + 20, items[0][0], 14, c["dim"], 400, "middle", cls="a", delay=2.4))
    lx, ly = 318, 104
    for i, (n, p, col) in enumerate(items):
        y = ly + i * 36
        d0 = 0.4 + i * 0.3
        k.add(f'<rect x="{lx}" y="{y}" width="16" height="16" rx="4" fill="{col or c["faint"]}"'
              f'{anim("p", d0)}/>')
        k.add(k.text(lx + 28, y + 13, n, 15, c["text"], 700, cls="a", delay=d0))
        k.add(k.text(W - 28, y + 13, f"{p:.1f}%".replace(".", ","), 15, c["dim"], 400, "end", cls="a",
                     delay=d0))
    k.add(k.text(28, H - 22, "cada cuadradito del anillo es un 1% de mi código", 12, c["faint"]))
    return k.svg()


def actividad(cfg: dict, theme: str, data: dict) -> str:
    W, H = 1280, 300
    days = data["dias"]
    weeks = [days[i:i + 7] for i in range(0, len(days), 7)]
    sums = [sum(n for _, n in w) for w in weeks]
    mr = data["mejor_rango"]
    label = (f"Mi actividad del último año en GitHub, semana a semana: {data['contribuciones']} contribuciones, "
             f"{data['activos']} días activos, racha actual de {data['actual']} día(s) y mejor racha de "
             f"{data['mejor']} día(s)" + (f" ({fecha(mr[0])} – {fecha(mr[1])})" if mr else "") + ".")
    if data["muestra"]:
        label += " (Datos de ejemplo.)"
    k = Card(W, H, theme, label)
    c = k.c
    k.defs.append(f'<linearGradient id="bar" x1="0" y1="1" x2="0" y2="0">'
                  f'<stop offset="0" stop-color="{c["server"]}"/><stop offset="1" stop-color="{c["ai"]}"/>'
                  f'</linearGradient>')
    k.frame("tráfico · contribuciones por semana")
    if data["muestra"]:
        k.add(muestra(k, W - 28, 22))
    x0, x1, base, top = 28, 872, 244, 80
    n = len(sums) or 1
    step = (x1 - x0) / n
    bw = step - 4
    mx = max(sums) or 1
    for g in (0.5, 1):
        y = base - (base - top) * g
        k.add(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{c["stroke"]}" '
              f'stroke-dasharray="3 5"/>')
    k.add(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="{c["stroke"]}"/>')
    meses = "ene feb mar abr may jun jul ago sep oct nov dic".split()
    last_m = None
    for i, (wk, s) in enumerate(zip(weeks, sums)):
        x = x0 + i * step + 2
        h = 0 if s == 0 else max(4, (base - top) * math.sqrt(s / mx))
        if h:
            k.add(f'<rect x="{x:.1f}" y="{base-h:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="2.5" '
                  f'fill="url(#bar)"{anim("d", 0.2 + i * 0.035)}/>')
        else:
            k.add(f'<rect x="{x:.1f}" y="{base-3}" width="{bw:.1f}" height="3" rx="1.5" fill="{c["node2"]}"/>')
        m = date.fromisoformat(wk[0][0]).month
        if m != last_m and i < n - 2:
            k.add(k.text(x, base + 22, meses[m - 1], 12, c["faint"]))
            last_m = m
    # side panel with the numbers
    px = 916
    k.add(f'<line x1="{px-20}" y1="80" x2="{px-20}" y2="{base+24}" stroke="{c["stroke"]}"/>')
    def dias(n):
        return f"{n} día" if n == 1 else f"{n} días"

    stats = [("racha actual", dias(data["actual"]), c["green"]),
             ("mejor racha", dias(data["mejor"]), c["kotlin"]),
             ("días activos", f"{data['activos']} / {len(days)}", c["ai"]),
             ("total", num(data["contribuciones"]), c["server"])]
    for i, (t, v, col) in enumerate(stats):
        y = 94 + i * 46
        d0 = 2.0 + i * 0.2
        k.add(f'<circle cx="{px+5}" cy="{y+8}" r="5" fill="{col}"{anim("p", d0)}/>')
        k.add(k.text(px + 20, y + 13, t, 14, c["dim"], cls="a", delay=d0))
        k.add(k.text(W - 28, y + 14, v, 18, c["text"], 700, "end", cls="a", delay=d0))
    if mr:
        k.add(k.text(px + 20, 286, f"mejor racha: {fecha(mr[0])} – {fecha(mr[1])}", 12, c["faint"]))
    return k.svg()
