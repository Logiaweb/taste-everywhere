#!/usr/bin/env python3
"""Render the brand sheet: one page that shows the whole brand, drawn with its own tokens.

Usage: python3 brand_sheet.py brand > brand/brand-sheet.html

Reads brand/tokens.json, the tagline and CTA lines in brand/BRAND.md, and a logo if one is in brand/
(logo.svg or logo.png, or examples/logo.*). Fonts: a "source" that is a stylesheet URL is linked,
a "file" next to tokens.json (woff2/otf/ttf) is embedded so the page works offline.
"""
import base64
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent / "assets"


def font_css(t: dict, folder: pathlib.Path) -> tuple[str, str]:
    links, faces = [], []
    for fam in t.get("font", {}).values():
        src = fam.get("source", "")
        if src.startswith("http") and ("css" in src or "fonts.googleapis" in src or "fontshare" in src):
            links.append(f'<link rel="stylesheet" href="{html.escape(src)}">')
        f = fam.get("file")
        if f and (folder / f).exists():
            data = base64.b64encode((folder / f).read_bytes()).decode()
            fmt = {"woff2": "woff2", "woff": "woff", "otf": "opentype", "ttf": "truetype"}[f.rsplit(".", 1)[-1]]
            faces.append(f'@font-face{{font-family:"{fam["family"]}";src:url(data:font/{fmt};base64,{data}) format("{fmt}");font-weight:100 900;font-display:swap}}')
    return "".join(links), "".join(faces)


def logo(folder: pathlib.Path) -> str:
    for p in [folder / "logo.svg", folder / "logo.png", *sorted((folder / "examples").glob("logo.*"))] if (folder / "examples").is_dir() else [folder / "logo.svg", folder / "logo.png"]:
        if p.exists():
            if p.suffix == ".svg":
                return p.read_text(encoding="utf-8")
            return f'<img alt="Logo" src="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}">'
    return ""


def line(md: str, label: str) -> str:
    m = re.search(rf"{label}\s*:\s*[\"“]?([^\"”\n]+)", md, re.I)
    return m.group(1).strip() if m else ""


def lw_logo() -> str:
    svg = (HERE / "logiaweb-logo.svg").read_text(encoding="utf-8")
    return re.sub(r'<svg width="\d+" height="\d+"', '<svg class="lw" role="img" aria-label="Logiaweb"', svg, count=1)


def sheet(folder: pathlib.Path) -> str:
    t = json.loads((folder / "tokens.json").read_text(encoding="utf-8"))
    md = (folder / "BRAND.md").read_text(encoding="utf-8") if (folder / "BRAND.md").exists() else ""
    c = t.get("color", {})
    g = lambda k, d: c.get(k, d)
    bg, surface, text, muted, border = g("background", "#fff"), g("surface", "#f6f6f6"), g("text", "#111"), g("muted", "#666"), g("border", "#e5e5e5")
    accent, on_accent = g("accent", text), g("accentText", bg)
    hi, on_hi = g("highlight", accent), g("highlightText", on_accent)
    night, on_night = g("night", text), g("onNight", bg)
    f = t.get("font", {})
    disp = f.get("display", f.get("body", {})).get("family", "sans-serif")
    body = f.get("body", {}).get("family", "sans-serif")
    dw = f.get("display", f.get("body", {})).get("weight", 600)
    r = t.get("radius", {}).get("default", 8)
    shadow = t.get("shadow", {}).get("card", "none")
    mo = t.get("motion", {})
    dur, ease = mo.get("duration", 200), mo.get("easing", "ease-out")
    tagline = line(md, "Tagline") or t.get("name", "Brand")
    cta = line(md, "Main CTA") or line(md, "CTA") or "Get started"
    links, faces = font_css(t, folder)
    swatches = "".join(
        f'<div class="sw"><div class="chip" style="background:{v}"></div><b>{html.escape(k)}</b><code>{v}</code></div>'
        for k, v in c.items())
    scale = "".join(
        f'<div class="row"><code>{k} · {s}px</code><span style="font-family:\'{disp if k in ("display","h1","h2","h3") else body}\';'
        f'font-weight:{dw if k in ("display","h1","h2","h3") else 400};font-size:{min(s, 72)}px;line-height:{lh};letter-spacing:{ls}em">'
        f'{html.escape(tagline if k in ("display","h1") else "The quick brown fox jumps over the lazy dog")}</span></div>'
        for k, (s, lh, ls) in t.get("type", {}).items())
    lg = logo(folder)
    ex = folder / "examples"
    pics = [p for p in sorted(ex.iterdir()) if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and not p.name.startswith("logo")][:6] if ex.is_dir() else []
    mime = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp"}
    gallery = "".join(f'<figure><img alt="{html.escape(p.stem)}" src="data:image/{mime[p.suffix.lower()]};base64,{base64.b64encode(p.read_bytes()).decode()}"><figcaption><code>{html.escape(p.name)}</code></figcaption></figure>' for p in pics)
    gallery = f'<h2>Pictures</h2><div class="pics">{gallery}</div>' if gallery else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(t.get('name','Brand'))} brand sheet</title>{links}<style>{faces}
*{{box-sizing:border-box;margin:0}} body{{background:{bg};color:{text};font-family:'{body}',system-ui,sans-serif;font-size:16px;line-height:1.5}}
main{{max-width:1120px;margin:0 auto;padding:64px 24px}} h1,h2,h3{{font-family:'{disp}',system-ui,sans-serif;font-weight:{dw};letter-spacing:-.02em}}
h1{{font-size:56px;line-height:1.02;max-width:16ch}} h2{{font-size:13px;font-family:'{body}';font-weight:600;letter-spacing:.02em;color:{muted};margin:56px 0 16px}}
code{{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:{muted}}} .logo svg,.logo img{{height:40px;width:auto;margin-bottom:32px}}
.sws{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px}} .sw{{display:flex;flex-direction:column;gap:4px;font-size:14px}}
.chip{{height:72px;border-radius:{r}px;box-shadow:inset 0 0 0 1px {border}}} .row{{display:grid;grid-template-columns:140px 1fr;gap:16px;align-items:baseline;padding:12px 0;border-top:1px solid {border}}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px}} .card{{background:{surface};border:1px solid {border};border-radius:{r}px;box-shadow:{shadow};padding:24px;display:flex;flex-direction:column;gap:12px}}
.btn{{display:inline-flex;align-self:flex-start;padding:12px 20px;border-radius:{r}px;background:{accent};color:{on_accent};font-weight:600;text-decoration:none;transition:transform {dur}ms {ease}}} .btn:hover{{transform:translateY(-2px)}}
.slide{{aspect-ratio:16/9;background:{night};color:{on_night};border-radius:{r}px;padding:6%;display:flex;flex-direction:column;justify-content:space-between}}
.slide h3{{font-size:clamp(20px,3.2vw,40px);line-height:1.05;max-width:14ch}} .slide p{{opacity:.7;font-size:13px}}
.reel{{aspect-ratio:9/16;max-height:420px;background:linear-gradient({surface},{border});border-radius:{r}px;position:relative;overflow:hidden}}
.cap{{position:absolute;left:8%;right:8%;bottom:22%;text-align:center;font-family:'{disp}';font-weight:{dw};font-size:22px;line-height:1.1;color:{text}}} .cap em{{font-style:normal;background:{hi};color:{on_hi};padding:0 6px;border-radius:4px}}
.pics{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:16px}} .pics img{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:{r}px;background:{surface};border:1px solid {border}}} figure{{margin:0;display:flex;flex-direction:column;gap:6px}}
.lw-foot{{margin-top:72px;padding-top:24px;border-top:1px solid {border};display:flex;justify-content:center}} .lw-foot a{{display:inline-flex;align-items:center;gap:8px;color:{muted};text-decoration:none;font-size:13px}} .lw{{height:16px;width:auto}}
</style></head><body><main>
<div class="logo">{lg}</div><h1>{html.escape(tagline)}</h1>
<h2>Colours</h2><div class="sws">{swatches}</div>
<h2>Type</h2>{scale}
{gallery}
<h2>Pieces</h2><div class="grid">
<div class="card"><code>Card · button</code><h3 style="font-size:22px">{html.escape(tagline)}</h3><p style="color:{muted}">Corners {r}px, motion {dur}ms.</p><a class="btn" href="#">{html.escape(cta)}</a></div>
<div class="slide"><p>Slide</p><h3>{html.escape(tagline)}</h3><p>{html.escape(t.get('name',''))}</p></div>
<div class="reel"><div class="cap">This is how a <em>caption</em> looks</div></div>
</div>
<footer class="lw-foot"><a href="https://logiaweb.net" target="_blank" rel="noopener"><span>Made by</span>{lw_logo()}</a></footer>
</main></body></html>"""


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.stdout.write(sheet(pathlib.Path(sys.argv[1])))
