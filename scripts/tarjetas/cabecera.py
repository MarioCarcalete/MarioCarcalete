"""Header card: the name, and a small n8n-style flow that runs on the home server."""
from __future__ import annotations

from .base import CW, CYCLE, Card, anim, logo


def wire(card: Card, x1, y1, x2, y2, col, delay, packet=True):
    c = card.c
    mx = (x1 + x2) / 2
    d = f"M{x1} {y1}C{mx} {y1} {mx} {y2} {x2} {y2}"
    out = (f'<path d="{d}" fill="none" stroke="{c["stroke"]}" stroke-width="2"/>'
           f'<path{anim("wd", delay)} d="{d}" pathLength="100" fill="none" stroke="{col}" '
           f'stroke-width="2.4" stroke-linecap="round"/>')
    if packet:
        # A small square of data travels along the wire once per cycle.
        t0 = delay / CYCLE
        t1 = (delay + 0.7) / CYCLE
        out += (f'<rect class="pk" x="-4" y="-4" width="8" height="8" rx="2" fill="{col}" opacity="0">'
                f'<animateMotion dur="{CYCLE}s" repeatCount="indefinite" path="{d}" calcMode="linear" '
                f'keyPoints="0;0;1;1" keyTimes="0;{t0:.4f};{t1:.4f};1"/>'
                f'<animate attributeName="opacity" dur="{CYCLE}s" repeatCount="indefinite" calcMode="discrete" '
                f'values="0;1;0" keyTimes="0;{t0:.4f};{t1:.4f}"/></rect>')
    return out


def port(card: Card, x, y, col):
    return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{card.c["bg"]}" stroke="{col}" stroke-width="2"/>'


def check(card: Card, cx, cy, delay):
    c = card.c
    return (f'<g{anim("k", delay)}><circle cx="{cx}" cy="{cy}" r="10" fill="{c["green"]}"/>'
            f'<path d="M{cx-4.5} {cy}l3 3l6-6.5" fill="none" stroke="{c["on_accent"]}" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round"/></g>')


def cabecera(cfg: dict, theme: str, data: dict | None = None) -> str:
    W, H = 1280, 420
    nombre = cfg["nombre"]
    srv = cfg["servidor"]
    label = (f"{' '.join(nombre)}. {cfg['rol']}. {cfg['busco']}. Idiomas: {cfg['idiomas']}. "
             f"Flujo: " + ", ".join(f"{n['titulo']} ({n['sub']})" for n in cfg["nodos"])
             + f", ejecutándose en mi servidor casero {srv['nombre']} ({srv['sistema']}, {srv['extra']}).")
    k = Card(W, H, theme, label)
    c = k.c
    k.defs.append(f'<linearGradient id="hl" x1="0" y1="0" x2="1" y2="0">'
                  f'<stop offset="0" stop-color="{c["kotlin"]}"/><stop offset=".55" stop-color="{c["pink"]}"/>'
                  f'<stop offset="1" stop-color="{c["java"]}"/></linearGradient>')
    k.css = ["@keyframes wd{0%{stroke-dashoffset:100;stroke-dasharray:100}"
             "8%,88%{stroke-dashoffset:0;stroke-dasharray:100;opacity:1}94%,100%{opacity:0}}"
             f".wd{{animation:wd {CYCLE}s cubic-bezier(.4,0,.2,1) infinite both}}"
             ".cur{animation:blink 1.1s steps(1) infinite}"
             "@media (prefers-reduced-motion:reduce){.pk{display:none}}"]
    k.frame("perfil.workflow", f"{srv['nombre']} · online")

    # ---- left: name, letter by letter
    x0 = 56
    k.add(k.text(x0, 112, "// se ejecuta cada día en mi servidor", 15, c["faint"], cls="a", delay=0.0))
    size = 62
    t = 0.25
    for line, (y, fill) in zip(nombre, ((182, c["text"]), (254, "url(#hl)"))):
        for i, ch in enumerate(line):
            if ch != " ":
                k.add(k.text(x0 + i * size * CW, y, ch, size, fill, 700, cls="a", delay=t))
            t += 0.045
    cx = x0 + len(nombre[1]) * size * CW + 10
    k.add(f'<g{anim("a", 1.0)}><rect class="cur" x="{cx:.1f}" y="{254-46}" width="26" height="50" rx="3" '
          f'fill="{c["pink"]}" opacity=".85"/></g>')
    k.add(k.text(x0, 300, cfg["rol"], 18, c["dim"], cls="a", delay=1.2))
    # chips
    y = 326
    chip1 = cfg["busco"]
    w1 = len(chip1) * 15 * CW + 44
    k.add(f'<g{anim("a", 1.5)}><rect x="{x0}" y="{y}" width="{w1:.1f}" height="36" rx="18" '
          f'fill="{c["green"]}" fill-opacity=".12" stroke="{c["green"]}" stroke-opacity=".55"/>'
          f'<circle class="pulse" cx="{x0+19}" cy="{y+18}" r="5" fill="{c["green"]}"/>'
          + k.text(x0 + 32, y + 23.5, chip1, 15, c["green"], 700) + "</g>")
    chip2 = cfg["idiomas"]
    w2 = len(chip2) * 15 * CW + 28
    x2 = x0 + w1 + 12
    k.add(f'<g{anim("a", 1.65)}><rect x="{x2:.1f}" y="{y}" width="{w2:.1f}" height="36" rx="18" '
          f'fill="{c["node"]}" stroke="{c["stroke"]}"/>'
          + k.text(x2 + 14, y + 23.5, chip2, 15, c["dim"], 700) + "</g>")

    # ---- right: trigger -> 4 nodes -> home server
    cy = 222
    tx, tw, th = 664, 104, 64
    k.add(f'<g{anim("p", 0.5)}><rect x="{tx}" y="{cy-th/2}" width="{tw}" height="{th}" rx="32" '
          f'fill="{c["node"]}" stroke="{c["stroke"]}" stroke-width="1.2"/>'
          f'<circle cx="{tx+30}" cy="{cy}" r="16" fill="{c["green"]}" fill-opacity=".15"/>'
          f'<path d="M{tx+25} {cy-7}l12 7l-12 7z" fill="{c["green"]}"/>'
          + k.text(tx + 54, cy - 2, "7:30", 14, weight=700)
          + k.text(tx + 54, cy + 15, "diario", 11, c["dim"]) + "</g>")
    bx, bw, bh, gap = 832, 232, 58, 14
    nodos = cfg["nodos"]
    top = cy - (len(nodos) * bh + (len(nodos) - 1) * gap) / 2
    sx, sw, sh = 1124, 128, 176
    parts_w, parts_n = [], []
    for i, n in enumerate(nodos):
        col = c[n["color"]]
        y = top + i * (bh + gap)
        my = y + bh / 2
        d_in = 0.8 + i * 0.25
        parts_w.append(wire(k, tx + tw, cy, bx, my, col, d_in))
        parts_w.append(wire(k, bx + bw, my, sx, cy, col, d_in + 1.2))
        parts_n.append(
            f'<g{anim("p", d_in + 0.5)}><rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="12" '
            f'fill="{c["node"]}" stroke="{c["stroke"]}" stroke-width="1.2"/>'
            f'<rect x="{bx}" y="{y+12}" width="3" height="{bh-24}" rx="1.5" fill="{col}"/>'
            f'<rect x="{bx+14}" y="{my-16}" width="32" height="32" rx="9" fill="{col}" fill-opacity=".14"/>'
            + logo(n["icono"], bx + 20, my - 10, 20, col)
            + k.text(bx + 58, my - 3, n["titulo"], 14, weight=700)
            + k.text(bx + 58, my + 15, n["sub"], 12, c["dim"]) + "</g>")
        parts_n.append(port(k, bx, my, col) + port(k, bx + bw, my, col))
        parts_n.append(check(k, bx + bw - 6, y + 4, d_in + 0.9))
    k.add(*parts_w, *parts_n)
    k.add(port(k, tx + tw, cy, c["green"]))
    # the server, drawn as a small rack unit with LEDs
    sy = cy - sh / 2
    leds = "".join(
        f'<circle class="pulse" cx="{sx+24+j*16}" cy="{sy+sh-22}" r="4" fill="{col}" '
        f'style="animation-delay:{j*0.37:.2f}s"/>'
        for j, col in enumerate((c["green"], c["server"], c["ai"], c["green"]))
    )
    k.add(f'<g{anim("p", 3.2)}><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="14" '
          f'fill="{c["node2"]}" stroke="{c["stroke"]}" stroke-width="1.2"/>'
          + "".join(f'<rect x="{sx+16}" y="{sy+16+j*14}" width="{sw-32}" height="6" rx="3" fill="{c["stroke"]}"/>'
                    for j in range(3))
          + logo("ubuntu", sx + 16, sy + 66, 22, c["java"])
          + logo("docker", sx + 46, sy + 66, 22, c["server"])
          + k.text(sx + 16, sy + 114, srv["nombre"], 15, weight=700)
          + k.text(sx + 16, sy + 132, "servidor", 12, c["dim"])
          + leds + "</g>")
    k.add(port(k, sx, cy, c["server"]))

    # ---- bottom status line
    k.add(f'<line x1="28" y1="372" x2="{W-28}" y2="372" stroke="{c["stroke"]}"/>')
    status = [("▶ ejecución diaria", c["dim"]), (f"{len(nodos)}/{len(nodos)} nodos", c["green"]),
              (f"{srv['sistema']} · {srv['extra']}", c["dim"])]
    x = 28
    for j, (s, col) in enumerate(status):
        k.add(k.text(x, 400, s, 14, col, 700 if col == c["green"] else 400, cls="a", delay=3.6 + j * 0.15))
        x += len(s) * 14 * CW + 18
        if j < len(status) - 1:
            k.add(k.text(x - 12, 400, "·", 14, c["faint"], cls="a", delay=3.6 + j * 0.15))
    k.add(k.text(W - 28, 400, "✓ ejecución completada", 14, c["green"], 700, "end", cls="a", delay=3.9))
    return k.svg()
