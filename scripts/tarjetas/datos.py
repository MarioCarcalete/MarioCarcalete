"""Loads perfil/datos/github.json, or sample data (clearly labelled) when it is missing."""
from __future__ import annotations

import json
import random
from datetime import date, timedelta

from .base import ROOT

DATA = ROOT / "perfil" / "datos" / "github.json"


def _sample() -> dict:
    rnd = random.Random(7)
    end = date.today()
    start = end - timedelta(days=364 + (end.weekday() + 1) % 7)
    days = []
    d = start
    while d <= end:
        busy = d.weekday() < 5 and d.month not in (7, 8)
        n = rnd.choice([0, 0, 1, 2, 3, 5]) if busy else rnd.choice([0, 0, 0, 1])
        days.append([d.isoformat(), n])
        d += timedelta(days=1)
    return {
        "muestra": True, "actualizado": end.isoformat(),
        "contribuciones": sum(n for _, n in days), "commits": 180, "prs": 12, "issues": 2,
        "repos": 6, "estrellas": 0, "seguidores": 3,
        "lenguajes": [
            {"nombre": "Java", "bytes": 267678, "color": "#b07219"},
            {"nombre": "Kotlin", "bytes": 22183, "color": "#A97BFF"},
            {"nombre": "Python", "bytes": 10616, "color": "#3572A5"},
            {"nombre": "HTML", "bytes": 4249, "color": "#e34c26"},
            {"nombre": "JavaScript", "bytes": 3362, "color": "#f1e05a"},
        ],
        "dias": days,
    }


def rachas(days: list) -> dict:
    """Longest and current streak of days with at least one contribution."""
    best = cur = 0
    best_end = None
    for i, (d, n) in enumerate(days):
        cur = cur + 1 if n > 0 else 0
        if cur > best:
            best, best_end = cur, i
    best_range = (days[best_end - best + 1][0], days[best_end][0]) if best else None
    # current: count back from today; today may still be empty
    i = len(days) - 1
    if i >= 0 and days[i][1] == 0:
        i -= 1
    now = 0
    while i >= 0 and days[i][1] > 0:
        now += 1
        i -= 1
    return {"mejor": best, "mejor_rango": best_range, "actual": now,
            "activos": sum(1 for _, n in days if n > 0)}


def cargar() -> dict:
    if DATA.exists():
        data = json.loads(DATA.read_text(encoding="utf-8"))
        data["muestra"] = False
    else:
        data = _sample()
    data.update(rachas(data["dias"]))
    return data
