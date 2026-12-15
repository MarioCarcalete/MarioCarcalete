"""Shared pieces for the profile cards: colours, font, text and animation helpers."""
from __future__ import annotations

import base64
import io
from functools import lru_cache
from html import escape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "assets" / "fonts"
ICONS = ROOT / "assets" / "iconos"

CYCLE = 12  # seconds: build, hold, clear, build again
FONT = "'JBM','JetBrains Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
CW = 0.6  # character width of JetBrains Mono, in em

THEMES = {
    "oscuro": {
        "bg": "#15171c", "dot": "#262a33", "node": "#1d2027", "node2": "#23272f",
        "stroke": "#323743", "text": "#e6e8ec", "dim": "#8a909c", "faint": "#5c6370",
        "kotlin": "#a97bff", "java": "#f0883e", "ai": "#2dd4bf", "green": "#4ade80",
        "server": "#60a5fa", "pink": "#f472b6", "yellow": "#facc15", "red": "#f87171",
        "on_accent": "#0d0f13",
    },
    "claro": {
        "bg": "#ffffff", "dot": "#e3e6eb", "node": "#f6f8fa", "node2": "#eef1f4",
        "stroke": "#d0d7de", "text": "#1f2328", "dim": "#59636e", "faint": "#8c959f",
        "kotlin": "#8250df", "java": "#bc4c00", "ai": "#0b8a7c", "green": "#1a7f37",
        "server": "#0969da", "pink": "#bf3989", "yellow": "#9a6700", "red": "#cf222e",
        "on_accent": "#ffffff",
    },
}


@lru_cache(maxsize=None)
def _font(weight: str, chars: str) -> str:
    fname = {"400": "JetBrainsMono-Regular.ttf", "700": "JetBrainsMono-Bold.ttf"}[weight]
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = []
    f = TTFont(FONTS / fname, recalcTimestamp=False)
    s = subset.Subsetter(opts)
    s.populate(text=chars)
    s.subset(f)
    buf = io.BytesIO()
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def font_face(text: str) -> str:
    """Embeds JetBrains Mono, cut down to the characters the card uses."""
    chars = "".join(sorted(set(text + " .")))
    return "".join(
        f"@font-face{{font-family:'JBM';font-weight:{w};"
        f"src:url(data:font/woff2;base64,{_font(w, chars)}) format('woff2')}}"
        for w in ("400", "700"))


class Card:
    """Collects SVG parts and every piece of text, so the font can be cut down."""

    def __init__(self, w: int, h: int, theme: str, label: str):
        self.w, self.h, self.c, self.label = w, h, THEMES[theme], label
        self.parts: list[str] = []
        self.used = label
        self.defs: list[str] = []

    def add(self, *s: str):
        self.parts.extend(s)

    def text(self, x, y, s, size=14, fill=None, weight=400, anchor="start", cls="", delay=None,
             extra="") -> str:
        self.used += s
        style = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ""
        c = f' class="{cls}"' if cls else ""
        return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill or self.c["text"]}" '
                f'font-weight="{weight}" text-anchor="{anchor}"{c}{style}{extra}>{escape(s)}</text>')

    def frame(self, title: str | None = None, right: str | None = None, right_col=None):
        """Card background with a dotted grid and an optional title bar."""
        c = self.c
        self.defs.append(f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
                         f'<circle cx="2" cy="2" r="1.2" fill="{c["dot"]}"/></pattern>')
        self.add(f'<rect x=".5" y=".5" width="{self.w-1}" height="{self.h-1}" rx="18" fill="{c["bg"]}" '
                 f'stroke="{c["stroke"]}"/>',
                 f'<rect x="1" y="1" width="{self.w-2}" height="{self.h-2}" rx="17.5" fill="url(#dots)"/>')
        if title:
            self.add(self.text(28, 40, title, 15, c["dim"], 700))
        if right:
            col = right_col or c["green"]
            tw = len(right) * 13 * CW
            x = self.w - 28 - tw - 34
            self.add(f'<rect x="{x:.1f}" y="20" width="{tw+34:.1f}" height="28" rx="14" fill="{c["node"]}" '
                     f'stroke="{c["stroke"]}"/>',
                     f'<circle class="pulse" cx="{x+16:.1f}" cy="34" r="4.5" fill="{col}"/>',
                     self.text(x + 27, 38.5, right, 13, col, 700))

    def svg(self) -> str:
        c = self.c
        css = (f"text{{font-family:{FONT};white-space:pre}}"
               ".a,.p,.r,.d,.k{animation-duration:%ds;animation-iteration-count:infinite;"
               "animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.8,.2,1)}"
               ".p,.k{transform-box:fill-box;transform-origin:center}"
               ".r{transform-box:fill-box;transform-origin:left center}"
               ".d{transform-box:fill-box;transform-origin:center bottom}"
               ".a{animation-name:a}.p{animation-name:p}.r{animation-name:r}.d{animation-name:d}"
               ".k{animation-name:k}"
               "@keyframes a{0%%{opacity:0;transform:translateY(8px)}5%%,88%%{opacity:1;transform:none}"
               "94%%,100%%{opacity:0;transform:none}}"
               "@keyframes p{0%%{opacity:0;transform:scale(.3)}4%%{opacity:1;transform:scale(1.15)}"
               "7%%,88%%{opacity:1;transform:none}94%%,100%%{opacity:0;transform:scale(.6)}}"
               "@keyframes r{0%%{transform:scaleX(0)}10%%,88%%{transform:none;opacity:1}"
               "94%%,100%%{transform:none;opacity:0}}"
               "@keyframes d{0%%{transform:scaleY(0)}8%%,88%%{transform:none;opacity:1}"
               "94%%,100%%{transform:none;opacity:0}}"
               "@keyframes k{0%%,2%%{opacity:0;transform:scale(.2)}6%%{opacity:1;transform:scale(1.3)}"
               "9%%,88%%{opacity:1;transform:none}94%%,100%%{opacity:0}}"
               ".pulse{animation:pulse 1.8s ease-in-out infinite}@keyframes pulse{50%%{opacity:.25}}"
               ".flow{animation:flow 1s linear infinite}@keyframes flow{to{stroke-dashoffset:-24}}"
               ".blink{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%%{opacity:0}}"
               "@media (prefers-reduced-motion:reduce){*{animation:none!important}}") % CYCLE
        extra_css = "".join(getattr(self, "css", []))
        label = escape(self.label)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{label}"><title>{label}</title>'
                f'<style>{font_face(self.used)}{css}{extra_css}</style>'
                f'<defs>{"".join(self.defs)}</defs>{"".join(self.parts)}</svg>')


def anim(cls: str, delay: float) -> str:
    return f' class="{cls}" style="animation-delay:{delay:.2f}s"'


@lru_cache(maxsize=None)
def logo_path(slug: str) -> str | None:
    """Path data of a Simple Icons logo (24x24), vendored in assets/iconos."""
    p = ICONS / f"{slug}.svg"
    if not p.exists():
        return None
    import re
    m = re.search(r' d="([^"]+)"', p.read_text())
    return m.group(1) if m else None


def logo(slug: str, x: float, y: float, size: float, fill: str) -> str:
    d = logo_path(slug)
    if not d:
        return ""
    s = size / 24
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" d="{d}" fill="{fill}"/>'


def muestra(card: Card, x: float, y: float) -> str:
    """Small label shown on cards that use sample data instead of real numbers."""
    c = card.c
    s = "datos de ejemplo"
    w = len(s) * 12 * CW + 20
    return (f'<rect x="{x-w:.1f}" y="{y}" width="{w:.1f}" height="24" rx="6" fill="{c["yellow"]}" '
            f'fill-opacity=".14"/>' + card.text(x - w / 2, y + 16.5, s, 12, c["yellow"], 700, "middle"))


def num(n: int) -> str:
    """1234 -> 1.234, the Spanish way."""
    return f"{n:,}".replace(",", ".")


def fecha(iso: str) -> str:
    meses = "ene feb mar abr may jun jul ago sep oct nov dic".split()
    y, m, d = iso.split("-")
    return f"{int(d)} {meses[int(m) - 1]}"
