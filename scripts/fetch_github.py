#!/usr/bin/env python3
"""Reads my public GitHub numbers and saves them to perfil/datos/github.json.

Needs GITHUB_TOKEN (the GitHub Action passes its own). Without a token it
prints a message and exits without an error, and the cards use sample data.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "perfil" / "datos" / "github.json"

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Sin GITHUB_TOKEN: no descargo nada y las tarjetas usan datos de ejemplo.")
        return
    cfg = json.loads((ROOT / "perfil" / "config.json").read_text(encoding="utf-8"))
    login = cfg["usuario"]
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    if "errors" in res:
        sys.exit(f"GitHub devolvió errores: {res['errors']}")
    u = res["data"]["user"]
    cc = u["contributionsCollection"]
    ignore = {k.lower(): set(v) for k, v in cfg.get("lenguajes_ignorar", {}).items()}
    langs: dict[str, dict] = {}
    for repo in u["repositories"]["nodes"]:
        skip = ignore.get(repo["name"].lower(), set())
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            if name in skip:
                continue
            item = langs.setdefault(name, {"nombre": name, "bytes": 0, "color": e["node"]["color"]})
            item["bytes"] += e["size"]
    days = [[d["date"], d["contributionCount"]]
            for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    data = {
        "usuario": login,
        "actualizado": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "contribuciones": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "repos": u["repositories"]["totalCount"],
        "estrellas": sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
        "seguidores": u["followers"]["totalCount"],
        "lenguajes": sorted(langs.values(), key=lambda x: -x["bytes"]),
        "dias": days,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Guardado {OUT.relative_to(ROOT)}: {data['contribuciones']} contribuciones en el último año.")


if __name__ == "__main__":
    main()
