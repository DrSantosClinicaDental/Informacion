#!/usr/bin/env python3
"""Plantillas 2027 de la Clínica Dental Dr. Santos (sistema de imagen nuevo).

Uso (desde la raíz del repositorio):
  python3 _marketing/plantillas.py spec.json CARPETA_SALIDA

spec.json es una lista de diseños. Campos comunes:
  "name"     nombre del archivo
  "layout"   "foto" | "guia" | "precio" | "pregunta" | "aviso"
  "tema"     "claro" (papel) | "oscuro" (petróleo)   [opcional]
  "etiqueta" línea pequeña arriba (ej. "Guía rápida")
  "titulo"   titular; *palabra* sale en cursiva de acento
  "texto"    párrafo corto (opcional)
  "nota"     línea pequeña arriba del pie (ej. "Contenido informativo; no sustituye una valoración dental.")
Por layout:
  foto:     "foto" (ruta dentro del repo), "foco" (CSS object-position, opcional)
  guia:     "puntos": [["Título", "detalle"], ...]  (3 a 5)
  precio:   "precio", "moneda", "incluye": [...], "vigencia"
  pregunta: "sello" (ej. "Mito"), "respuesta"
  aviso:    "lineas": [["Dato", "detalle"], ...], "grande" (dirección u hora)
Salida: NOMBRE.jpg de 1080x1350 (Instagram/Facebook 4:5).
Reglas: guía _marketing/README.md (sección "Sistema de imagen 2027").
"""
import html, json, pathlib, re, sys
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(__file__).resolve().parent.parent
F = REPO / "_marketing" / "fonts"
LOGO_N = (REPO / "img" / "brand" / "logo-black.png").as_uri()
LOGO_B = (REPO / "img" / "brand" / "logo-white.png").as_uri()
W, H = 1080, 1350

# Tokens (iguales al sitio web, assets/css/site.css)
C = dict(papel="#fbf8f3", crema="#fff5e9", linea="#e7e1d6", petroleo="#0f4d5c", petroleo_d="#0a3a46",
         tinta="#12313a", gris="#56707a", coral="#e7553c", coral_t="#b83a25", verde="#26d367", cielo="#e3f2f4")

def e(s):
    s = html.escape(s or "")
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s.replace("\n", "<br>")

def fonts():
    return (f"@font-face{{font-family:News;font-style:normal;font-weight:200 800;src:url('{(F/'newsreader-latin-opsz-normal.woff2').as_uri()}')}}"
            f"@font-face{{font-family:News;font-style:italic;font-weight:200 800;src:url('{(F/'newsreader-latin-opsz-italic.woff2').as_uri()}')}}"
            + "".join(f"@font-face{{font-family:Atk;font-weight:{w};src:url('{(F/f'atkinson-hyperlegible-next-latin-{w}-normal.woff2').as_uri()}')}}" for w in (400, 600, 700)))

def css(osc):
    bg, fg, sub, acc, rule = ((C["petroleo"], "#fbf8f3", "#d7e6e9", "#f6c9bd", "rgba(255,255,255,.22)") if osc
                              else (C["papel"], C["tinta"], C["gris"], C["coral_t"], C["linea"]))
    return fonts() + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#999}}
.f{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{bg};color:{fg};font-family:Atk,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.in{{position:absolute;inset:0;padding:80px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:24px}}
.logo{{height:60px;width:auto}}
.et{{font:600 26px/1 Atk;letter-spacing:.02em;color:{acc};display:flex;align-items:center;gap:16px}}
.et:before{{content:"";width:44px;height:3px;background:currentColor;display:block}}
h1{{font-family:News;font-weight:500;font-optical-sizing:auto;letter-spacing:-.018em;line-height:1.02;text-wrap:balance}}
h1 em{{font-style:italic;font-weight:500;color:{acc}}}
.tx{{font:400 34px/1.42 Atk;color:{sub};max-width:860px;text-wrap:pretty}}
.pie{{margin-top:auto;border-top:3px solid {rule};padding-top:26px;display:flex;justify-content:space-between;align-items:flex-end;gap:20px}}
.wa{{font:700 34px/1 Atk;display:flex;align-items:center;gap:14px;white-space:nowrap}}
.wa i{{width:22px;height:22px;border-radius:50%;background:{C['verde']};display:block;flex:none}}
.wa small{{font:600 24px/1 Atk;color:{sub};margin-left:6px}}
.nota{{margin-top:auto;padding-bottom:16px;font:400 21px/1.3 Atk;color:{sub}}}
.nota+.pie{{margin-top:0}}
.ced{{font:400 20px/1.35 Atk;color:{sub};text-align:right;max-width:430px}}
/* foto */
.ph{{position:absolute;left:0;top:0;width:100%;height:56%;object-fit:cover}}
.foto .in{{top:56%;padding-top:42px}}
.foto .logo-ph{{position:absolute;left:80px;top:70px;height:60px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.35))}}
/* guía */
ol{{list-style:none;margin-top:42px;display:grid;gap:0;border-top:3px solid {rule}}}
ol li{{display:grid;grid-template-columns:86px 1fr;gap:18px;padding:22px 0;border-bottom:3px solid {rule};align-items:baseline}}
ol .n{{font:500 64px/0.9 News;color:{acc}}}
ol b{{display:block;font:700 34px/1.2 Atk}}
ol span{{display:block;font:400 27px/1.38 Atk;color:{sub};margin-top:6px}}
/* precio */
.pr{{display:flex;align-items:flex-start;gap:14px;margin-top:56px}}
.pr .m{{font:500 300px/0.82 News;letter-spacing:-.04em;font-variant-numeric:lining-nums}}
.pr .u{{font:700 34px/1 Atk;margin-top:20px;color:{sub}}}
.inc{{margin-top:44px;font:700 26px/1 Atk;color:{acc};letter-spacing:.02em}}
ul{{list-style:none;margin-top:14px;border-top:3px solid {rule}}}
ul li{{font:600 36px/1.2 Atk;padding:18px 0;border-bottom:3px solid {rule};display:flex;gap:18px;align-items:center}}
ul li:before{{content:"";width:14px;height:14px;border-radius:50%;background:{acc};flex:none}}
.vig{{font:400 28px/1.4 Atk;color:{sub};margin-top:24px}}
/* pregunta */
.sello{{display:inline-block;align-self:flex-start;font:700 26px/1 Atk;letter-spacing:.06em;text-transform:uppercase;border:3px solid currentColor;padding:12px 18px 10px;border-radius:6px;color:{acc};margin-top:40px}}
.resp{{font:400 44px/1.4 Atk;margin-top:30px;max-width:900px;text-wrap:pretty}}
/* aviso */
.big{{font:500 60px/1.1 News;letter-spacing:-.01em;margin-top:30px}}
dl{{margin-top:40px;border-top:3px solid {rule}}}
dl div{{padding:20px 0;border-bottom:3px solid {rule};display:grid;grid-template-columns:250px 1fr;gap:24px}}
dt{{font:700 28px/1.3 Atk;color:{acc}}}
dd{{font:400 30px/1.35 Atk}}
"""

def pie(d, osc):
    nota = f'<p class="nota">{e(d["nota"])}</p>' if d.get("nota") else ""
    return (f'{nota}<div class="pie"><div class="wa"><i></i>614 780 4673<small>WhatsApp</small></div>'
            f'<div class="ced">{e(d.get("pie", "Dr. Roberto Santos · Cirujano Dentista UACJ · Céd. Prof. 15499482"))}</div></div>')

def size(t, base, per):
    n = len(re.sub(r"[*\n]", "", t or ""))
    return max(base - per * max(0, n - 22), int(base * .62))

def body(d):
    osc = d.get("tema") == "oscuro"
    lay = d["layout"]
    logo = LOGO_B if osc else LOGO_N
    et = f'<div class="et">{e(d.get("etiqueta"))}</div>' if d.get("etiqueta") else "<span></span>"
    top = f'<div class="top"><img class="logo" src="{logo}">{et}</div>'
    tx = f'<p class="tx" style="margin-top:28px">{e(d.get("texto"))}</p>' if d.get("texto") else ""
    if lay == "foto":
        ph = (REPO / d["foto"]).as_uri()
        fs = d.get("tam") or size(d["titulo"], 80, 1.1)
        inner = (f'<img class="ph" src="{ph}" style="object-position:{d.get("foco","50% 50%")}">'
                 f'<div class="in">{top}<h1 style="font-size:{fs}px;margin-top:34px">{e(d["titulo"])}</h1>'
                 f'{tx.replace("margin-top:28px","margin-top:18px;font-size:30px")}{pie(d, osc)}</div>')
        return f'<div class="f foto">{inner}</div>', osc
    fs = d.get("tam") or size(d["titulo"], 112 if lay in ("pregunta", "precio") else 104, 1.6)
    h1 = f'<h1 style="font-size:{fs}px;margin-top:{d.get("aire", 64)}px">{e(d["titulo"])}</h1>'
    if lay == "guia":
        pts = "".join(f'<li><span class="n">{i}</span><div><b>{e(a)}</b><span>{e(b)}</span></div></li>' for i, (a, b) in enumerate(d["puntos"], 1))
        mid = f"{h1}{tx}<ol>{pts}</ol>"
    elif lay == "precio":
        inc = "".join(f"<li>{e(x)}</li>" for x in d.get("incluye", []))
        mid = (f'{h1}<div class="pr"><span class="m">{e(d["precio"])}</span><span class="u">{e(d.get("moneda","MXN"))}</span></div>'
               f'<div class="inc">Incluye</div><ul>{inc}</ul><p class="vig">{e(d.get("vigencia"))}</p>')
    elif lay == "pregunta":
        mid = f'{h1}<span class="sello">{e(d.get("sello","Respuesta"))}</span><p class="resp">{e(d.get("respuesta"))}</p>'
    elif lay == "aviso":
        dl = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in d.get("lineas", []))
        big = f'<p class="big">{e(d.get("grande"))}</p>' if d.get("grande") else ""
        mid = f"{h1}{big}{tx}<dl>{dl}</dl>"
    else:
        raise SystemExit(f"layout desconocido: {lay}")
    return f'<div class="f"><div class="in">{top}{mid}{pie(d, osc)}</div></div>', osc

def render(specs, out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for d in specs:
            htm, osc = body(d)
            tmp = out / f".{d['name']}.html"
            tmp.write_text(f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{css(osc)}</style></head><body>{htm}</body></html>", encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.wait_for_load_state("load")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(150)
            over = pg.evaluate("(()=>{const i=document.querySelector('.in');return i.scrollHeight-i.clientHeight})()") > 2
            if over:
                print(f"AVISO: el texto no cabe en {d['name']}", file=sys.stderr)
            pg.locator(".f").screenshot(path=str(out / f"{d['name']}.jpg"), type="jpeg", quality=92)
            tmp.unlink()
            print(out / f"{d['name']}.jpg")
        b.close()

if __name__ == "__main__":
    render(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2])
