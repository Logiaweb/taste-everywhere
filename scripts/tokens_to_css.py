#!/usr/bin/env python3
"""Turn brand/tokens.json into CSS variables and text classes: python3 tokens_to_css.py brand/tokens.json"""
import json
import sys


def css(t: dict) -> str:
    out = [f"/* {t.get('name', 'Brand')} tokens. Generated from tokens.json by taste-everywhere: edit the JSON, not this file. */"]
    for fam in t.get("font", {}).values():
        src = fam.get("source", "")
        if src.startswith("http"):
            out.append(f'@import url("{src}");')
    out.append(":root {")
    for k, v in t.get("color", {}).items():
        out.append(f"  --color-{k}: {v};")
    for k, fam in t.get("font", {}).items():
        out.append(f"  --font-{k}: \"{fam['family']}\", ui-sans-serif, system-ui, sans-serif;")
    for k, v in t.get("radius", {}).items():
        out.append(f"  --radius-{k}: {v}px;")
    if "border" in t:
        out.append(f"  --border-width: {t['border'].get('width', 1)}px;")
    for k, v in t.get("shadow", {}).items():
        out.append(f"  --shadow-{k}: {v};")
    if "space" in t:
        out.append(f"  --space: {t['space'].get('unit', 8)}px;")
    if "motion" in t:
        out.append(f"  --duration: {t['motion'].get('duration', 200)}ms;")
        out.append(f"  --easing: {t['motion'].get('easing', 'ease-out')};")
    out.append("}")
    disp = "display" if "display" in t.get("font", {}) else "body"
    for k, (size, lh, ls) in t.get("type", {}).items():
        fam = disp if k in ("display", "h1", "h2", "h3") else "body"
        w = t["font"].get(fam, {}).get("weight", 400)
        out.append(f".t-{k} {{ font-family: var(--font-{fam}); font-weight: {w}; font-size: {size}px; line-height: {lh}; letter-spacing: {ls}em; }}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.stdout.write(css(json.load(open(sys.argv[1], encoding="utf-8"))))
