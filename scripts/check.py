#!/usr/bin/env python3
"""Check that the catalog, folders, and marketplace agree. No dependencies."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
cat = json.loads((R / "catalog.json").read_text(encoding="utf-8"))
market = json.loads((R / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
gitmodules = (R / ".gitmodules").read_text(encoding="utf-8") if (R / ".gitmodules").exists() else ""
errors = []
for c in cat:
    if c["mode"] == "included":
        d = R / c["path"]
        for f in ("LICENSE", "README.md", ".claude-plugin/plugin.json"):
            if not (d / f).exists(): errors.append(f"{c['path']}: missing {f}")
        for s in c["skills"]:
            if not (d / "skills" / s["name"] / "SKILL.md").exists(): errors.append(f"{c['path']}: missing skill {s['name']}")
    else:
        if f"path = {c['path']}" not in gitmodules: errors.append(f"{c['path']}: not a submodule")
        if not (R / "linked" / f"{c['slug']}.md").exists(): errors.append(f"linked/{c['slug']}.md missing")
names = {p["name"] for p in market["plugins"]}
want = {c["plugin"] for c in cat if c["mode"] == "included"}
if names != want: errors.append(f"marketplace differs from collections: {sorted(names ^ want)}")
readme = (R / "README.md").read_text(encoding="utf-8")
for c in cat:
    if f'id="{c["slug"]}"' not in readme: errors.append(f"README misses {c['slug']}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"{len(cat)} repositories, {sum(len(c['skills']) for c in cat)} skills, {len(names)} plugins. OK")
