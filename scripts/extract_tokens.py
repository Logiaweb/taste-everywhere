#!/usr/bin/env python3
"""Read-only scan of a project for brand values: colours, fonts, corners, shadows and motion.

Usage: python3 extract_tokens.py <project folder>   (prints JSON)

It reads CSS, SCSS, Tailwind configs, layout files and style guide markdown, never node_modules or builds.
Every value comes with the files it was found in and how often, so you can see which ones are real brand
values and which were used once in a test page. Variables named like colours, fonts, radius, shadow or
easing are listed first because they're usually the theme.
"""
import collections
import json
import pathlib
import re
import sys

SKIP = {"node_modules", ".next", "dist", "build", ".git", "out", ".vercel", ".turbo", "coverage", "_archive"}
EXT = {".css", ".scss", ".sass", ".less", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".md", ".html", ".astro", ".svelte", ".vue"}
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
VAR = re.compile(r"(--[a-zA-Z0-9-_]+)\s*:\s*([^;}{\n]+)")
FONT_IMPORT = re.compile(r"(?:from\s+['\"]next/font/google['\"]|fonts\.googleapis\.com/css2\?family=)([^'\"\n&]+)")
NEXT_FONT = re.compile(r"import\s*\{([^}]+)\}\s*from\s*['\"]next/font/google['\"]")
LOCAL_FONT = re.compile(r"(?:src|path)\s*:\s*['\"]([^'\"]+\.(?:woff2?|otf|ttf))['\"]")
FAMILY = re.compile(r"font-family\s*:\s*([^;}{\n]+)")
EASE = re.compile(r"cubic-bezier\([^)]*\)")


def files(root: pathlib.Path):
    for p in root.rglob("*"):
        if p.is_file() and p.suffix in EXT and not (set(p.relative_to(root).parts) & SKIP) and p.stat().st_size < 400_000:
            yield p


def main(root: pathlib.Path):
    colours = collections.defaultdict(lambda: {"count": 0, "files": set()})
    variables = {}
    fonts = collections.defaultdict(set)
    eases = collections.defaultdict(set)
    for p in files(root):
        rel = str(p.relative_to(root))
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        styling = p.suffix in {".css", ".scss", ".sass", ".less"} or "tailwind" in p.name or "theme" in p.name.lower()
        for h in HEX.findall(text):
            h = h.lower()
            if len(h) == 4:
                h = "#" + "".join(c * 2 for c in h[1:])
            colours[h]["count"] += 1
            colours[h]["files"].add(rel)
        if styling:
            for name, value in VAR.findall(text):
                if re.search(r"color|colour|bg|background|text|ink|accent|primary|surface|border|muted|font|radius|shadow|ease|duration|space|night", name, re.I):
                    variables.setdefault(name, {"value": value.strip(), "file": rel})
            for fam in FAMILY.findall(text):
                fonts[fam.strip().split(",")[0].strip("'\" ")].add(rel)
        for m in NEXT_FONT.findall(text):
            for f in m.split(","):
                f = f.strip()
                if f:
                    fonts[f.replace("_", " ")].add(rel)
        for f in FONT_IMPORT.findall(text):
            fonts[f.split(":")[0].replace("+", " ")].add(rel)
        for f in LOCAL_FONT.findall(text):
            fonts["local file: " + pathlib.Path(f).stem].add(rel)
        for e in EASE.findall(text):
            eases[e.replace(" ", "")].add(rel)

    top = sorted(colours.items(), key=lambda kv: -kv[1]["count"])[:40]
    out = {
        "project": str(root),
        "theme_variables": variables,
        "colours_by_use": [{"hex": h, "count": v["count"], "files": sorted(v["files"])[:5]} for h, v in top],
        "fonts": {k: sorted(v)[:5] for k, v in fonts.items() if re.fullmatch(r"[A-Za-z][\w :.-]*", k) and not k.startswith("var")},
        "easings": {k: sorted(v)[:5] for k, v in eases.items() if "$" not in k},
        "style_guides": sorted(str(p.relative_to(root)) for p in files(root)
                                if re.search(r"style-?guide|design|brand|moodboard|strategy", p.name, re.I) and p.suffix == ".md")[:20],
    }
    json.dump(out, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(pathlib.Path(sys.argv[1]).resolve())
