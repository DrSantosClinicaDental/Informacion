#!/usr/bin/env python3
"""Genera todo el sitio clinicadentaldrsantos.com.

Uso (desde la raíz del repositorio):  python3 _src/build.py
Edita los textos en _src/contenido.py y vuelve a ejecutar. La carpeta _src no se
publica (GitHub Pages ignora las carpetas que empiezan con "_")."""
import html, json, os, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from contenido import *  # noqa: F401,F403  (datos y textos)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = lambda s: html.escape(s, quote=True)
def hid(start, end):
    """'hidden' unless the notice is active on the build date (avoids a layout shift)."""
    return "" if (not start or TODAY >= start) and TODAY <= end else " hidden"
def wa(text): return f"https://wa.me/{WA_NUM}?text={quote(text)}"

ICON = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5-.1-.1-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.5 1.3 4.9L2 22l5.2-1.4c1.4.8 3.1 1.2 4.8 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4.5" width="18" height="17" rx="3"/><path d="M8 2.5v4M16 2.5v4M3 10h18"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
 "pain": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 6c-3-2.5-8-3-10.5-.8S3 11.5 4 15c1 3.2 2.5 5 3 9s1.3 6 2.8 6 2-3.3 2.6-6.5S13.8 19 16 19s2.4 1.3 3 4.5 1 6.5 2.6 6.5 2.3-2 2.8-6 2-5.8 3-9-.1-7.6-2.5-9.8S19 3.5 16 6z"/><path d="M24 3l2 3M28 8l-3 1M8 3 6 6"/></svg>',
 "implant": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4h14c1 0 2 1 1.6 2.5L23 11H9L7.4 6.5C7 5 8 4 9 4z"/><path d="M12 11v3h8v-3M13 14h6l-1 14h-4z"/><path d="M12.5 18h7M12.8 22h6.4"/></svg>',
 "crown": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 4 6-8 6 8 5-4-2 12H7z"/><path d="M8 28h16"/></svg>',
 "spark": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 3c.8 6.5 5.5 11.2 12 12-6.5.8-11.2 5.5-12 12-.8-6.5-5.5-11.2-12-12 6.5-.8 11.2-5.5 12-12z"/></svg>',
 "smile": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="16" cy="16" r="12"/><path d="M10 18c1.5 3 3.5 4.5 6 4.5s4.5-1.5 6-4.5z"/><path d="M12 12h.01M20 12h.01"/></svg>',
 "wisdom": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8c2-3 6-3 9-1.5C19 5 23 5 25 8s1 7-1 10-2 9-4 9-2-5-4-5-2 5-4 5-2-6-4-9-3-7-1-10z"/><path d="M11 11h10"/></svg>',
 "clean": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 26 20 12M17 9l6 6M20 6l2-2 6 6-2 2"/><path d="M5 9h4M7 7v4M24 22h4M26 20v4"/></svg>',
 "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 17h14v-5l-2-5H7l-2 5zM5 12h14"/><circle cx="8" cy="17" r="2"/><circle cx="16" cy="17" r="2"/></svg>',
 "cert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 8 5-3 5 3-1.5-8"/></svg>',
 "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>',
}

GTAG = """<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17076577011"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-17076577011');gtag('config','G-3TRSR7Y18D');</script>
<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zupfswn3cs");</script>"""

def clinic_ld():
    return {"@type": "Dentist", "@id": BASE + "/#clinica", "name": "Clínica Dental Dr. Santos", "alternateName": "Dr. Santos Dental Clinic",
            "url": BASE + "/", "logo": BASE + "/logo.png", "image": [BASE + "/img/clinica/sala-de-espera-nueva-2.jpg", BASE + "/img/clinica/consultorio-dental-juarez-2.jpg"],
            "telephone": "+52 614 780 4673", "priceRange": "$$",
            "address": {"@type": "PostalAddress", "streetAddress": "Av. Plutarco Elías Calles 315 Sur, Col. El Colegio", "addressLocality": "Ciudad Juárez", "addressRegion": "Chihuahua", "postalCode": "32340", "addressCountry": "MX"},
            "geo": {"@type": "GeoCoordinates", "latitude": 31.7342347, "longitude": -106.440706},
            "hasMap": MAPS, "areaServed": ["Ciudad Juárez", "El Paso, TX"],
            "openingHoursSpecification": [
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "08:00", "closes": "19:00"},
                {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "10:00", "closes": "17:00"}],
            "paymentAccepted": "Efectivo, tarjeta, transferencia", "sameAs": [FB, IG]}

def layout(L, path, title, desc, body, alt=None, faq=None, crumb=None, noindex=False, extra_ld=None, extra_head=""):
    T = UI[L]; url = BASE + path
    graph = [clinic_ld(), {"@type": "WebPage", "@id": url + "#pagina", "url": url, "name": title, "description": desc, "inLanguage": L, "about": {"@id": BASE + "/#clinica"}}]
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": T["home"], "item": BASE + T["home_path"]},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    if extra_ld: graph += extra_ld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    hl = ""
    if alt:
        en, es = (url, BASE + alt) if L == "en" else (BASE + alt, url)
        hl = f'<link rel="alternate" hreflang="es" href="{es}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="x-default" href="{es}">'
    switch = alt or ("/en/" if L == "es" else "/")
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    verify = '<meta name="google-site-verification" content="xyeJJTvvOo68bhuf375WYLqLHYxQ3wFQsYK5HRERKW4">' if path == "/" else ""
    nav = "".join(f'<a href="{h}" class="hide-m">{e(n)}</a>' for h, n in T["nav"])
    agendar_top = (f'<a class="btn btn-cta" href="/agenda">{ICON["cal"]}<span>{T["book_short"]}</span></a>' if L == "es"
                   else f'<a class="btn btn-wa" href="{wa(T["wa_default"])}" target="_blank" rel="noopener">{ICON["wa"]}<span>{T["book_short"]}</span></a>')
    barra = (f'<a class="cta" href="/agenda">{ICON["cal"]} Agendar</a><a class="wa" href="{wa(T["wa_default"])}" target="_blank" rel="noopener">{ICON["wa"]} WhatsApp</a><a href="tel:+526147804673">{ICON["phone"]}{T["call"]}</a>' if L == "es"
             else f'<a class="wa" href="{wa(T["wa_default"])}" target="_blank" rel="noopener">{ICON["wa"]} WhatsApp</a><a href="tel:+526147804673">{ICON["phone"]}{T["call"]}</a><a href="{DIRECTIONS}" target="_blank" rel="noopener">{ICON["pin"]}{T["directions"]}</a>')
    notice = f'<div class="notice teal" data-from="2026-12-15" data-until="2027-01-02"{hid("2026-12-15", "2027-01-02")}><div class="wrap">{T["closure"]}</div></div>'
    return f"""<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{verify}{robots}<link rel="canonical" href="{url}">{hl}{extra_head}
<meta property="og:type" content="website"><meta property="og:locale" content="{"es_MX" if L == "es" else "en_US"}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/web/og.jpg">
<meta name="theme-color" content="#0f4d5c">
<link rel="icon" href="/logo.png">
<link rel="preload" href="/assets/fonts/newsreader-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/atkinson-hyperlegible-next-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
<script type="application/ld+json">{ld}</script>
{GTAG}
</head>
<body>
<a class="sr" href="#main">{T["skip"]}</a>
<header class="top"><div class="wrap">
<a class="logo" href="{T["home_path"]}"><img src="/img/brand/logo-black.png" alt="{e(T["brand"])}" width="141" height="36"></a>
<nav class="nav" aria-label="{T["menu"]}">{nav}<a class="lang" href="{switch}" hreflang="{"en" if L == "es" else "es"}">{T["switch"]}</a>
{agendar_top}</nav>
</div></header>
{notice}
<main id="main">
{body}
</main>
{footer(L)}
<nav class="bar-m" aria-label="{T["quick"]}">
{barra}
</nav>
<script src="/assets/js/site.js?v={VERSION}" defer></script>
</body>
</html>
"""

def footer(L):
    T = UI[L]
    links = "".join(f'<li><a href="{h}">{e(n)}</a></li>' for h, n in T["foot_links"])
    return f"""<footer class="foot"><div class="wrap">
<div><img src="/img/brand/logo-white.png" alt="{e(T["brand"])}" width="150" height="38" style="height:38px;width:auto;margin-bottom:14px">
<p>{T["foot_about"]}</p>
<p><a href="{wa(T["wa_default"])}" target="_blank" rel="noopener">WhatsApp 614 780 4673</a></p></div>
<div><h3>{T["visit"]}</h3><p>Av. Plutarco Elías Calles 315 Sur, Col. El Colegio, 32340 Cd. Juárez, Chih.<br>{T["landmark"]}</p>
<p>{T["hours_short"]}</p><p><a href="{DIRECTIONS}" target="_blank" rel="noopener">{T["directions_long"]} →</a></p></div>
<div><h3>{T["more"]}</h3><ul>{links}</ul></div>
<p class="legal">{T["legal"]} · <a href="/aviso-de-privacidad/">{T["privacy"]}</a> · <a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="{IG}" target="_blank" rel="noopener">Instagram</a></p>
</div></footer>"""

# ------------------------------------------------------------------ bloques
def btns(L, wa_text, light=False):
    T = UI[L]
    if L == "es":
        return (f'<div class="btns"><a class="btn btn-cta" href="/agenda">{ICON["cal"]}{T["book_online"]}</a>'
                f'<a class="btn {"btn-ghost" if light else "btn-line"}" href="{wa(wa_text)}" target="_blank" rel="noopener">{ICON["wa"]}WhatsApp</a></div>'
                f'<p class="reassure">{T["reassure"]}</p>')
    return (f'<div class="btns"><a class="btn btn-wa" href="{wa(wa_text)}" target="_blank" rel="noopener">{ICON["wa"]}{T["book"]}</a>'
            f'<a class="btn {"btn-ghost" if light else "btn-dark"}" href="tel:+526147804673">{ICON["phone"]}{T["call"]} 614 780 4673</a></div>'
            f'<p class="reassure">{T["reassure"]}</p>')

def quote_html(r, L, stars=True):
    t = r["en"] if L == "en" else r["es"]
    note = ' <span class="muted small">(translated from Spanish)</span>' if L == "en" else ""
    return (f'<blockquote class="quote">{"<span class=stars aria-label=5>★★★★★</span>" if stars else ""}<p>“{e(t)}”</p>'
            f'<footer>{e(r["name"])} · {UI[L]["google_review"]}{note}</footer></blockquote>')

def hours_table(L):
    T = UI[L]
    return ('<table class="hours"><tbody>' +
            f'<tr data-d="1 2 3 4 5 6"><td>{T["days_ws"]}</td><td>{T["h_ws"]}</td></tr>'
            f'<tr data-d="0"><td>{T["day_sun"]}</td><td>{T["h_sun"]}</td></tr></tbody></table>')

def visit_block(L, photos=True):
    T = UI[L]
    ph = ""
    if photos:
        ph = ('<div class="photos">' + "".join(f'<img src="/img/web/{f}" alt="{e(a[L])}" loading="lazy" width="700" height="525">' for f, a in PHOTOS) + '</div>')
    return f"""<section class="sec" id="ubicacion"><div class="wrap">
<div class="sec-head"><span class="kicker">{T["visit_kicker"]}</span><h2>{T["visit_title"]}</h2><p>{T["visit_sub"]}</p></div>
<div class="visit"><div class="box">
<p class="open" data-open><i></i><span>{T["hours"]}</span></p>
<h3>Av. Plutarco Elías Calles 315 Sur</h3>
<p class="muted">Col. El Colegio, 32340 Cd. Juárez, Chih.<br>{T["landmark"]}<br>{T["parking"]}</p>
{hours_table(L)}
<p class="small muted">{T["appt_only"]}</p>
<div class="btns"><a class="btn btn-dark" href="{DIRECTIONS}" target="_blank" rel="noopener">{ICON["pin"]}{T["directions_long"]}</a>
<a class="btn btn-wa" href="{wa(T["wa_default"])}" target="_blank" rel="noopener">{ICON["wa"]}WhatsApp</a></div>
</div>
<div class="map"><iframe title="{T["map_title"]}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>
{ph}
</div></section>"""

def faq_block(L, items, title=None, mas=False):
    T = UI[L]
    qs = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)
    link = '<p style="margin-top:14px"><a href="/Preguntas">Ver todas las preguntas →</a></p>' if mas and L == "es" else ""
    return f'<section class="sec" id="preguntas"><div class="wrap"><div class="sec-head"><h2>{title or T["faq_title"]}</h2></div><div class="faq">{qs}</div>{link}</div></section>'

def cta_block(L, wa_text, title=None, text=None):
    T = UI[L]
    return f'<section class="sec cta"><div class="wrap"><h2>{title or T["cta_title"]}</h2><p>{text or T["cta_text"]}</p>{btns(L, wa_text, light=True)}</div></section>'

def route_svg(L):
    T = UI[L]
    return f'''<svg viewBox="0 0 520 330" role="img" aria-label="{T["route_alt"]}" style="width:100%;height:auto;display:block">
<rect width="520" height="330" rx="18" fill="#eef7f8"/>
<rect x="0" y="0" width="520" height="132" rx="18" fill="#f6fbfb"/>
<path d="M0 132 C110 112 170 160 270 146 S430 118 520 140 V174 C430 152 360 182 270 178 S110 150 0 170z" fill="#8ccbd6"/>
<text x="22" y="40" font-family="Atkinson, sans-serif" font-weight="700" font-size="15" fill="#0f4d5c" opacity=".6">EL PASO, TX</text>
<text x="22" y="214" font-family="Atkinson, sans-serif" font-weight="700" font-size="15" fill="#0f4d5c" opacity=".6">CD. JUÁREZ</text>
<text x="380" y="166" font-family="Atkinson, sans-serif" font-weight="600" font-size="12" fill="#fff">Río Bravo</text>
<rect x="196" y="92" width="34" height="110" rx="6" fill="#fff" stroke="#0f4d5c" stroke-width="3"/>
<path d="M213 102v90" stroke="#0f4d5c" stroke-width="2" stroke-dasharray="7 6"/>
<rect x="238" y="104" width="150" height="40" rx="10" fill="#fff"/><text x="248" y="121" font-family="Atkinson, sans-serif" font-weight="700" font-size="11.5" fill="#0f4d5c">Puente Córdova</text><text x="248" y="136" font-family="Atkinson, sans-serif" font-size="11" fill="#0f4d5c">de las Américas</text>
<path d="M213 212 C213 250 300 236 330 262 S360 292 372 300" stroke="#e7553c" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 13" fill="none"/>
<g transform="translate(262,226)"><rect x="0" y="8" width="48" height="18" rx="6" fill="#e7553c"/><path d="M7 8l7-9h19l7 9z" fill="#e7553c"/><circle cx="12" cy="27" r="5" fill="#0f4d5c"/><circle cx="36" cy="27" r="5" fill="#0f4d5c"/></g>
<g transform="translate(352,236)"><path d="M20 0C9 0 0 9 0 20c0 15 20 34 20 34s20-19 20-34C40 9 31 0 20 0z" fill="#0f4d5c"/><circle cx="20" cy="19" r="8" fill="#fff"/></g>
<rect x="398" y="252" width="108" height="40" rx="10" fill="#fff"/><text x="408" y="269" font-family="Atkinson, sans-serif" font-weight="700" font-size="11.5" fill="#0f4d5c">{T["clinic"]}</text><text x="408" y="284" font-family="Atkinson, sans-serif" font-size="11" fill="#0f4d5c">Dr. Santos</text>
</svg>'''

# ------------------------------------------------------------------ páginas
def home(L):
    T = UI[L]; H = HOME[L]
    ext = lambda h: ' target="_blank" rel="noopener"' if h.startswith("http") else ""
    tiles = "".join(f'<a class="tile" href="{e(href)}"{ext(href)}><span class="ico">{ICON[ic]}</span><h3>{e(t)}</h3><p>{e(d)}</p><span class="go">{e(go)} →</span></a>' for ic, t, d, go, href in H["tiles"])
    rungs = "".join(f'<div class="rung"><div><b>{e(t)}</b><span>{e(d)}</span></div><div class="bar" style="width:{w}%"></div></div>' for t, d, w in H["ladder"])
    quotes = "".join(quote_html(REVIEWS[k], L) for k in ("jaqueline", "annalise"))
    steps = "".join(f'<div class="step"><h3>{e(t)}</h3><p class="muted">{e(d)}</p>{f"<span class=price>{e(pr)}</span>" if pr else ""}</div>' for t, d, pr in H["steps"])
    plan = "".join(f'<li><span class="n">{i+1}</span><b>{e(t)}</b><span class="tag {"ok" if ok else ""}">{e(tag)}</span></li>' for i, (t, tag, ok) in enumerate(H["plan_items"]))
    ep_ticks = "".join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in H["ep_ticks"])
    body = f"""
<section class="hero"><div class="wrap">
<div>
<a class="rating" href="{MAPS}" target="_blank" rel="noopener"><span class="stars">★★★★★</span> {T["rating"]}</a>
<h1>{H["h1"]}</h1>
<p class="lead">{H["lead"]}</p>
{btns(L, T["wa_default"], light=True)}
<div class="creds"><span>{ICON["cert"]}{T["cred_doc"]}</span><span>{ICON["car"]}{T["cred_bridge"]}</span><span>{ICON["card"]}{T["cred_pay"]}</span></div>
</div>
<div class="hero-art">
<figure class="hero-foto"><img src="/img/web/sala-de-espera-2.webp" alt="{e(PHOTOS[2][1][L])}" width="1400" height="1050" fetchpriority="high"></figure>
<div class="float-quote">“{e(REVIEWS["rafael"]["en" if L == "en" else "es_short"])}”<b>{REVIEWS["rafael"]["name"]} · {T["google_review"]}</b></div>
</div>
</div></section>

<div class="notice" data-until="2026-12-23"{hid(None, "2026-12-23")}><div class="wrap"><span>{H["promo"]}</span><a href="{H["promo_href"]}">{T["see_more"]} →</a></div></div>

<section class="sec" id="tratamientos"><div class="wrap">
<div class="sec-head"><span class="kicker">{H["need_kicker"]}</span><h2>{H["need_title"]}</h2><p>{H["need_sub"]}</p></div>
<div class="tiles">{tiles}</div>
<p class="muted" style="margin-top:18px">{H["need_more"]}</p>
</div></section>

<section class="sec cream"><div class="wrap">
<div class="sec-head"><span class="kicker">{H["visit1_kicker"]}</span><h2>{H["visit1_title"]}</h2><p>{H["visit1_sub"]}</p></div>
<div class="steps">{steps}</div>
</div></section>



<section class="sec cream" id="opiniones"><div class="wrap">
<div class="sec-head"><span class="kicker">{H["rev_kicker"]}</span><h2>{H["rev_title"]}</h2></div>
<div class="reviews"><div class="score"><div class="big">4.8</div><div class="stars">★★★★★</div><p>{H["rev_score"]}</p><a href="{MAPS}" target="_blank" rel="noopener">{T["read_reviews"]} →</a></div>
<div class="quotes">{quotes}</div></div>
</div></section>

<section class="sec"><div class="wrap doc">
<div class="doc-card"><div class="monogram">DS</div><h3 style="color:#fff;font-size:1.4rem">{H["doc_name"]}</h3><p style="color:#cfe5e8">{H["doc_role"]}</p>
<dl><dt>{H["doc_uni_l"]}</dt><dd>{H["doc_uni"]}</dd><dt>{H["doc_ced_l"]}</dt><dd>15499482 · <a href="https://www.cedulaprofesional.sep.gob.mx/" target="_blank" rel="noopener">{H["doc_verify"]}</a></dd></dl></div>
<div><span class="kicker">{H["doc_kicker"]}</span><h2>{H["doc_title"]}</h2><p class="muted">{H["doc_text"]}</p></div>
</div></section>

<section class="sec ep"><div class="wrap">
<div><span class="kicker">{H["ep_kicker"]}</span><h2>{H["ep_title"]}</h2><ul class="ticks">{ep_ticks}</ul>
<div class="btns"><a class="btn btn-wa" href="{wa(H["ep_wa"])}" target="_blank" rel="noopener">{ICON["wa"]}{H["ep_btn"]}</a><a class="btn btn-ghost" href="{H["ep_href"]}" style="color:var(--teal)">{H["ep_more"]}</a></div></div>
<div class="route">{route_svg(L)}</div>
</div></section>

{visit_block(L, photos=False)}
{faq_block(L, H["faq"][:4], mas=True)}
{cta_block(L, T["wa_default"])}
"""
    return layout(L, H["path"], H["title"], H["desc"], body, alt=H["alt"], faq=H["faq"])

def service(L, s):
    T = UI[L]
    price = ""
    prices = s.get("price") or []
    if prices and isinstance(prices, tuple): prices = [prices]
    for pr in prices:
        pv, pl, until, note = (tuple(pr) + ("",))[:4]
        attr = f' data-until="{until}"' if until else ""
        price += f'<div class="price-card"{attr}><span>{e(pl)}</span><b>{e(pv)}</b><span>{e(note)}</span></div>'
    rel = "".join(f'<a href="{h}">{e(n)}</a>' for h, n in RELATED[L] if h != s["path"])
    rv = REVIEWS[s.get("review", "carolina")]
    body = f"""
<section class="page-hero"><div class="wrap">
<div><p class="crumbs"><a href="{T["home_path"]}">{T["home"]}</a> / {e(s["crumb"])}</p>
<h1>{s["h1"]}</h1><p class="lead">{s["intro"]}</p>{btns(L, s["wa"], light=True)}</div>
<div>{price}</div>
</div></section>
<section class="sec"><div class="wrap cols">
<article class="prose">{s["body"]}<p class="note">{T["disclaimer"]}</p></article>
<aside class="aside">
<div class="box"><h3>{T["first_visit"]}</h3><p class="muted small">{T["first_visit_text"]}</p><a class="btn btn-wa" style="width:100%" href="{wa(s["wa"])}" target="_blank" rel="noopener">{ICON["wa"]}{T["book"]}</a></div>
{quote_html(rv, L)}
<div class="box"><h3>{T["also"]}</h3><div class="related">{rel}</div></div>
</aside>
</div></section>
{faq_block(L, s["faq"]) if s.get("faq") else ""}
{visit_block(L, photos=False)}
{cta_block(L, s["wa"])}
"""
    return layout(L, s["path"], s["title"], s["desc"], body, alt=s.get("alt"), faq=s.get("faq"), crumb=s["crumb"])

AGENDA_HEAD = '<link rel="stylesheet" href="/assets/css/agenda.css?v=20261223a">'
AGENDA_JS = '<script src="/assets/js/agenda.js?v=20261223a" defer></script>'

def agenda():
    L = "es"; T = UI[L]; A = AGENDA
    motivos = e(json.dumps(A["motivos"], ensure_ascii=False))
    body = f"""
<section class="page-hero"><div class="wrap"><div><p class="crumbs"><a href="/">Inicio</a> / Agenda</p><h1>{A["h1"]}</h1><p class="lead">{A["intro"]}</p>
<ul class="confianza">{"".join(f"<li>{e(x)}</li>" for x in A["trust"])}</ul></div><div></div></div></section>
<section class="sec" style="padding-top:28px"><div class="wrap cols">
<div><div class="ag" data-agenda="nueva" data-conv="AW-17076577011/ZVOZCNqAqpIbEPPF384_" data-motivos="{motivos}"><noscript>Para agendar en línea activa JavaScript, o escríbenos por WhatsApp.</noscript></div>
<p class="muted small" style="margin-top:16px">{A["wa_alt"]} <a href="{wa(T["wa_default"])}" target="_blank" rel="noopener">WhatsApp 614 780 4673</a></p></div>
<aside class="aside"><div class="box"><h3>{T["first_visit"]}</h3><p class="muted small">{T["first_visit_text"]}</p></div>{quote_html(REVIEWS["luis"], L)}</aside>
</div></section>
{visit_block(L, photos=False)}
{AGENDA_JS}
"""
    return layout(L, "/agenda", A["title"], A["desc"], body, crumb="Agenda", extra_head=AGENDA_HEAD)

def proxima():
    L = "es"; T = UI[L]; P = PROXIMA
    body = f"""
<section class="page-hero"><div class="wrap"><div><h1>{P["h1"]}</h1><p class="lead">{P["intro"]}</p></div><div></div></div></section>
<section class="sec" style="padding-top:28px"><div class="wrap">
<div class="ag" data-agenda="proxima" style="margin:0 auto"><noscript>Para agendar en línea activa JavaScript, o escríbenos por WhatsApp.</noscript></div>
<p class="muted small" style="margin:16px auto 0;max-width:760px">¿Dudas sobre qué cita necesitas? <a href="{wa("Hola, soy paciente y quiero agendar mi próxima cita.")}" target="_blank" rel="noopener">Escríbenos por WhatsApp</a>.</p>
</div></section>
{AGENDA_JS}
"""
    return layout(L, "/proxima-cita", P["title"], P["desc"], body, noindex=True, extra_head=AGENDA_HEAD)

def preguntas():
    L = "es"; P = PREGUNTAS
    groups = "".join(f'<h2 style="margin-top:1.2em">{e(g)}</h2><div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items) + '</div>' for g, items in P["groups"])
    allq = [qa for _, items in P["groups"] for qa in items]
    body = f"""<section class="page-hero"><div class="wrap"><div><p class="crumbs"><a href="/">Inicio</a> / Preguntas frecuentes</p><h1>Preguntas frecuentes</h1><p class="lead">{P["intro"]}</p></div><div></div></div></section>
<section class="sec"><div class="wrap">{groups}</div></section>{cta_block(L, UI[L]["wa_default"])}"""
    return layout(L, "/Preguntas", P["title"], P["desc"], body, faq=allq, crumb="Preguntas frecuentes")

def aviso():
    L = "es"
    secs = "".join(f'<h2>{e(t)}</h2><p>{x}</p>' for t, x in AVISO["secciones"])
    body = f"""<section class="page-hero"><div class="wrap"><div><p class="crumbs"><a href="/">Inicio</a> / Aviso de privacidad</p><h1>Aviso de privacidad</h1><p class="lead">{AVISO["intro"]}</p></div><div></div></div></section>
<section class="sec"><div class="wrap"><article class="prose" style="max-width:860px">{secs}<p class="note">Última actualización: {AVISO["fecha"]}</p></article></div></section>"""
    return layout(L, "/aviso-de-privacidad/", "Aviso de privacidad | Clínica Dental Dr. Santos", "Aviso de privacidad del sitio web de la Clínica Dental Dr. Santos en Ciudad Juárez.", body, crumb="Aviso de privacidad")

def confirmacion():
    L = "es"; T = UI[L]
    body = f"""<section class="sec"><div class="wrap" style="max-width:720px;text-align:center">
<div class="monogram" style="margin:0 auto 18px;background:#dcf8e7;color:#0c6b35">✓</div>
<h1 style="font-size:2.2rem">¡Recibimos tu solicitud!</h1>
<p class="muted">Te contactaremos por WhatsApp o llamada para confirmar tu cita. Si es urgente o quieres avanzar más rápido, escríbenos directamente.</p>
<div class="btns" style="justify-content:center"><a class="btn btn-wa" href="{wa(T["wa_default"])}" target="_blank" rel="noopener">{ICON["wa"]}{T["book"]}</a><a class="btn btn-dark" href="/">Volver al inicio</a></div>
</div></section>"""
    return layout(L, "/confirmacion.html", "Solicitud recibida | Clínica Dental Dr. Santos", "Recibimos tu solicitud de cita.", body, noindex=True)

def redirect(to):
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Redirigiendo…</title>
<link rel="canonical" href="{BASE}{to}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}">
<script>location.replace("{to}"+location.search)</script></head><body><p><a href="{to}">Continuar</a></p></body></html>"""

def out(path, html_):
    p = os.path.join(ROOT, path.lstrip("/"))
    if path.endswith("/"): p = os.path.join(p, "index.html")
    elif not path.endswith(".html"): p += ".html"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html_)
    return p.replace(ROOT, "")

def sitemap(paths):
    rows = []
    for path, alt in paths:
        x = f"  <url><loc>{BASE}{path}</loc><lastmod>{TODAY}</lastmod>"
        if alt:
            en, es = (path, alt) if path.startswith("/en/") else (alt, path)
            x += f'<xhtml:link rel="alternate" hreflang="es" href="{BASE}{es}"/><xhtml:link rel="alternate" hreflang="en" href="{BASE}{en}"/>'
        rows.append(x + "</url>")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n"

if __name__ == "__main__":
    made, sm = [], []
    for L in ("es", "en"):
        made.append(out(HOME[L]["path"], home(L))); sm.append((HOME[L]["path"], HOME[L]["alt"]))
        for s in SERVICES[L]:
            made.append(out(s["path"], service(L, s))); sm.append((s["path"], s.get("alt")))
    made.append(out("/agenda", agenda())); sm.append(("/agenda", None))
    made.append(out("/proxima-cita", proxima()))
    made.append(out("/Preguntas", preguntas())); sm.append(("/Preguntas", None))
    made.append(out("/aviso-de-privacidad/", aviso())); sm.append(("/aviso-de-privacidad/", None))
    made.append(out("/confirmacion.html", confirmacion()))
    for old, new in REDIRECTS.items():
        made.append(out(old, redirect(new)))
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap(sm))
    print("\n".join(made)); print(len(made), "archivos")
