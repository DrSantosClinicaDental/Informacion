#!/usr/bin/env python3
"""Render on-brand post images for Clínica Dental Dr. Santos.

Usage:
  python3 _marketing/render_post.py spec.json OUTPUT_DIR

spec.json is a list of designs. Each design:
  {
    "name": "slug-for-file",
    "layout": "photo" | "split" | "solid",
    "kicker": "small line above the headline (optional)",
    "headline": "Main headline (use \\n for line breaks)",
    "sub": "secondary line (optional)",
    "sub2": "third line, e.g. the other language (optional)",
    "bullets": ["optional", "list"],
    "cta": "+52 614 780 4673",
    "foot": "By appointment · Previa cita",
    "photo": "img/clinica/consultorio-dental-juarez-2.jpg"
  }
Outputs NAME-ig.jpg (1080x1350) and NAME-gbp.jpg (1200x900).
Requires: pip install playwright pillow (Chrome at /usr/bin/google-chrome or `playwright install chromium`).
Run from the repository root.
"""
import html, json, os, pathlib, shutil, sys
from PIL import Image
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(__file__).resolve().parent.parent
FONTS = REPO / "_marketing" / "fonts"
LOGO = REPO / "img" / "brand" / "logo-white.png"
WA_SVG = ('<svg viewBox="0 0 24 24" width="1.2em" height="1.2em" fill="#fff"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5-.1-.1-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.5 1.3 4.9L2 22l5.2-1.4c1.4.8 3.1 1.2 4.8 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2z"/></svg>')

def e(s): return html.escape(s or "").replace("\n", "<br>")

def css(w, h):
    fonts = "".join(f"@font-face{{font-family:Inter;font-weight:{x};src:url('{(FONTS / f'inter-latin-{x}-normal.woff2').as_uri()}')}}" for x in (400, 500, 600, 700, 800))
    tall = h > w
    return fonts + f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,Arial,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.f{{position:relative;overflow:hidden;width:{w}px;height:{h}px}}
.c{{position:absolute;inset:0;display:flex;flex-direction:column;padding:{72 if tall else 60}px}}
.logo{{height:{70 if tall else 60}px;align-self:flex-start}}
.k{{display:inline-block;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.35);border-radius:999px;padding:.4em 1em;font-weight:600;font-size:{28 if tall else 23}px;margin-bottom:24px}}
h1{{font-weight:800;line-height:1.03;letter-spacing:-.02em}}
.s{{font-weight:600;line-height:1.2;margin-top:18px}}
.s2{{font-weight:500;opacity:.9;margin-top:14px}}
ul{{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:{18 if tall else 12}px 24px;margin-top:{34 if tall else 24}px;font-weight:600;font-size:{30 if tall else 22}px}}
li{{display:flex;gap:12px;align-items:center}} li:before{{content:"✓";flex:none;width:1.15em;height:1.15em;border-radius:50%;background:#14b8a6;display:inline-flex;align-items:center;justify-content:center;font-size:.75em;font-weight:800}}
.row{{display:flex;align-items:center;gap:20px;flex-wrap:wrap;margin-top:{40 if tall else 28}px}}
.wa{{display:inline-flex;align-items:center;gap:.5em;background:#25D366;border-radius:18px;padding:.55em 1em;font-weight:700;font-size:{32 if tall else 25}px}}
.ft{{font-weight:500;opacity:.92;font-size:{24 if tall else 19}px}}"""

def body(d, w, h):
    tall = h > w
    photo = (REPO / d.get("photo", "img/clinica/sala-de-espera-clinica-dental-juarez-1.jpg")).as_uri()
    kick = f'<div class="k">{e(d.get("kicker"))}</div>' if d.get("kicker") else ""
    bl = "<ul>" + "".join(f"<li>{e(b)}</li>" for b in d.get("bullets", [])) + "</ul>" if d.get("bullets") else ""
    sub = f'<p class="s" style="font-size:{44 if tall else 34}px">{e(d.get("sub"))}</p>' if d.get("sub") else ""
    sub2 = f'<p class="s2" style="font-size:{30 if tall else 24}px">{e(d.get("sub2"))}</p>' if d.get("sub2") else ""
    row = f'<div class="row"><span class="wa">{WA_SVG} {e(d.get("cta", "+52 614 780 4673"))}</span><span class="ft">{e(d.get("foot", "Solo con cita previa · By appointment"))}</span></div>'
    hs = d.get("hsize") or (96 if tall else 76)
    lay = d.get("layout", "photo")
    if lay == "photo":
        bg = (f'<img src="{photo}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
              '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,51,85,.55) 0%,rgba(0,51,85,.78) 45%,rgba(13,148,136,.96) 100%)"></div>')
        inner = f'<div style="margin-top:auto">{kick}<h1 style="font-size:{hs}px">{e(d["headline"])}</h1>{sub}{sub2}{bl}{row}</div>'
    elif lay == "split":
        if tall:
            bg = (f'<div style="position:absolute;inset:0;background:linear-gradient(170deg,#003355 0%,#003355 50%,#0b5d6f 80%,#0d9488 100%)"></div>'
                  f'<img src="{photo}" style="position:absolute;left:0;top:0;width:100%;height:46%;object-fit:cover">'
                  '<div style="position:absolute;left:0;top:0;width:100%;height:46%;background:linear-gradient(180deg,rgba(0,51,85,.55) 0%,rgba(0,51,85,0) 35%,rgba(0,51,85,0) 60%,#003355 100%)"></div>')
            inner = f'<div style="margin-top:auto">{kick}<h1 style="font-size:{hs*0.82:.0f}px">{e(d["headline"])}</h1>{sub}{sub2}{bl}{row}</div>'
        else:
            bg = (f'<div style="position:absolute;inset:0;background:linear-gradient(170deg,#003355 0%,#003355 55%,#0b5d6f 85%,#0d9488 100%)"></div>'
                  f'<img src="{photo}" style="position:absolute;right:0;top:0;width:40%;height:100%;object-fit:cover">'
                  '<div style="position:absolute;right:0;top:0;width:40%;height:100%;background:linear-gradient(90deg,#003355 0%,rgba(0,51,85,0) 30%)"></div>')
            inner = f'<div style="margin-top:36px;max-width:56%">{kick}<h1 style="font-size:{hs*0.74:.0f}px">{e(d["headline"])}</h1>{sub}{sub2}{bl}</div><div style="margin-top:auto;max-width:56%">{row}</div>'
    else:  # solid
        bg = ('<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 10%,#14b8a6 0%,#0d9488 35%,#003355 100%)"></div>'
              '<div style="position:absolute;inset:0;opacity:.1;background-image:radial-gradient(#fff 2px,transparent 2px);background-size:46px 46px"></div>')
        inner = f'<div style="margin:auto 0;text-align:center">{kick}<h1 style="font-size:{hs}px">{e(d["headline"])}</h1>{sub}{sub2}{bl}</div><div style="display:flex;justify-content:center">{row}</div>'
        return f'<div class="f">{bg}<div class="c" style="align-items:center"><img class="logo" style="align-self:center" src="{LOGO.as_uri()}">{inner}</div></div>'
    return f'<div class="f">{bg}<div class="c"><img class="logo" src="{LOGO.as_uri()}">{inner}</div></div>'

def main():
    specs = json.load(open(sys.argv[1], encoding="utf-8"))
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    chrome = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        for d in specs:
            for tag, (w, h) in {"ig": (1080, 1350), "gbp": (1200, 900)}.items():
                tmp = out / f"_{d['name']}-{tag}.html"
                tmp.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{css(w, h)}</style></head><body>{body(d, w, h)}</body></html>", encoding="utf-8")
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.goto(tmp.as_uri(), wait_until="load"); pg.wait_for_timeout(300)
                png = out / f"_{d['name']}-{tag}.png"
                pg.screenshot(path=str(png)); pg.close()
                Image.open(png).convert("RGB").save(out / f"{d['name']}-{tag}.jpg", quality=90)
                tmp.unlink(); png.unlink()
                print("rendered", out / f"{d['name']}-{tag}.jpg")
        b.close()

if __name__ == "__main__":
    main()
