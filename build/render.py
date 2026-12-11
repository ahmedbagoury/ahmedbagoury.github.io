# -*- coding: utf-8 -*-
"""HTML components shared by every page."""
import json

BASE = "https://ahmedbagoury.github.io"
SITE_NAME = "Ahmed Bagoury (Ben Ghazi)"

ARROW = '<span class="arw" aria-hidden="true">→</span>'


def esc(s):
    return s


def head(C, *, path, title, desc, og, jsonld=None, noindex=False):
    lang = C["lang"]
    alt_path = C["alt_path"]
    canonical = BASE + path
    alt_url = BASE + alt_path
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    robots = '<meta name="robots" content="noindex,follow">\n' if noindex else ""
    return f"""<meta charset="utf-8">
{GOOGLE_TAG}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{BASE + (path if lang == 'en' else alt_path)}">
<link rel="alternate" hreflang="ar" href="{BASE + (alt_path if lang == 'en' else path)}">
<link rel="alternate" hreflang="x-default" href="{BASE + (path if lang == 'en' else alt_path)}">
<meta name="theme-color" content="#0D0D10" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#FBFAF7" media="(prefers-color-scheme: light)">
<meta name="author" content="{SITE_NAME}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{C['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}{og}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/og-en.png">
<link rel="preload" href="/assets/fonts/poppins-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/roboto-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v=20261211b">
<script>try{{var t=localStorage.getItem('ab-theme');if(t)document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}</script>
{ld}"""


def nav(C, home_base):
    n = C["nav"]
    return f"""<a class="skip" href="#main">{C['common']['skip']}</a>
<header class="nav" id="siteNav">
  <div class="shell nav-in">
    <a class="brand" href="{home_base}" aria-label="{C['name']}">
      <img class="wm-white" src="{C['wordmark']}" width="{C['wordmark_w']}" height="{C['wordmark_h']}" alt="{C['name']}" decoding="sync">
      <img class="wm-ink" src="{C['wordmark_alt']}" width="{C['wordmark_w']}" height="{C['wordmark_h']}" alt="" aria-hidden="true" decoding="sync">
    </a>
    <nav class="nav-links" id="navLinks" aria-label="{n['menu']}">
      <a href="{home_base}#help">{n['help']}</a>
      <a href="{home_base}#work">{n['work']}</a>
      <a href="{home_base}#how">{n['how']}</a>
      <a href="{home_base}#about">{n['about']}</a>
    </nav>
    <div class="nav-actions">
      <a class="lang" href="{C['nav']['lang_url']}" hreflang="{'ar' if C['lang'] == 'en' else 'en'}" lang="{'ar' if C['lang'] == 'en' else 'en'}">{n['lang_label']}</a>
      <button class="icon-btn" id="themeToggle" type="button" aria-pressed="false" data-light-label="{n['theme_light']}" data-dark-label="{n['theme_dark']}" aria-label="{n['theme_light']}">
        <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M18.7 5.3l-1.6 1.6M6.9 17.1l-1.6 1.6"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M20.2 14.6A8.2 8.2 0 1 1 9.4 3.8a6.6 6.6 0 0 0 10.8 10.8z"/></svg>
      </button>
      <a class="btn btn-primary btn-sm btn-nav" href="{home_base}#contact">{n['cta']}</a>
      <button class="burger" id="menuBtn" type="button" aria-expanded="false" aria-controls="navLinks" aria-label="{n['menu']}"><span></span></button>
    </div>
  </div>
</header>"""


def footer(C, home_base):
    f = C["footer"]
    cols = "".join(
        f'<div class="foot-col"><h4>{c["h"]}</h4>' +
        "".join(f'<a href="{l["h"]}">{l["t"]}</a>' for l in c["links"]) + "</div>"
        for c in f["cols"]
    )
    return f"""<footer class="foot">
  <div class="shell">
    <div class="foot-grid">
      <div class="foot-brand">
        <img class="wm-white" src="{C['wordmark']}" width="{C['wordmark_w']}" height="{C['wordmark_h']}" alt="{C['name']}" loading="lazy" decoding="async">
        <img class="wm-ink" src="{C['wordmark_alt']}" width="{C['wordmark_w']}" height="{C['wordmark_h']}" alt="" aria-hidden="true" loading="lazy" decoding="async">
        <p>{f['tagline']}</p>
      </div>
      {cols}
    </div>
    <div class="foot-bottom">
      <span>{f['rights']}</span>
      <a class="up" href="{home_base}#top">{f['top']} <span aria-hidden="true">↑</span></a>
    </div>
  </div>
</footer>"""


def board_modal(C):
    return f"""<div class="modal" id="boardModal" role="dialog" aria-modal="true" aria-labelledby="boardTitle" aria-hidden="true">
  <div class="modal-in">
    <div class="modal-bar">
      <h3 id="boardTitle">{C['common']['board_title']}</h3>
      <button class="modal-close" type="button">{C['common']['close']} <span aria-hidden="true">✕</span></button>
    </div>
    <div class="modal-img"><img id="boardImg" alt=""></div>
  </div>
</div>"""


def form(C, *, anchor=None):
    f = C["form"]
    fh = C["landings"]
    services = "".join(
        f'<input class="chip-in" type="radio" name="service" id="svc-{i}" value="{s}">'
        f'<label class="chip-lbl" for="svc-{i}">{s}</label>'
        for i, s in enumerate(f["services"])
    )
    budgets = "".join(f'<option value="{b}">{b}</option>' for b in f["budgets"])
    aid = f' id="{anchor}"' if anchor else ""
    return f"""<div class="form-card"{aid}>
  <div class="form-head">
    <h3>{f['title']}</h3>
    <span>{f['subtitle']}</span>
  </div>
  <form id="inquiryForm" novalidate>
    <div class="form-grid">
      <div class="field">
        <label for="f-name">{f['name']} <span class="req" aria-hidden="true">*</span></label>
        <input id="f-name" name="name" type="text" autocomplete="name" placeholder="{f['name_ph']}" required>
        <span class="err" role="alert">{f['err_name']}</span>
      </div>
      <div class="field">
        <label for="f-email">{f['email']} <span class="req" aria-hidden="true">*</span></label>
        <input id="f-email" name="email" type="email" autocomplete="email" placeholder="{f['email_ph']}" required>
        <span class="err" role="alert">{f['err_email']}</span>
      </div>
      <div class="field">
        <label for="f-company">{f['company']} <span class="req" aria-hidden="true">*</span></label>
        <input id="f-company" name="company" type="text" autocomplete="organization" placeholder="{f['company_ph']}" required>
        <span class="err" role="alert">{f['err_company']}</span>
      </div>
      <div class="field">
        <label for="f-website">{f['website']} <span class="hint">({f['website_opt']})</span></label>
        <input id="f-website" name="website" type="url" autocomplete="url" placeholder="{f['website_ph']}">
      </div>
      <div class="field col-2" id="serviceField">
        <label>{f['service']} <span class="req" aria-hidden="true">*</span></label>
        <div class="chips" role="radiogroup" aria-label="{f['service']}">{services}</div>
        <span class="err" role="alert">{f['err_service']}</span>
      </div>
      <div class="field col-2">
        <label for="f-budget">{f['budget']} <span class="hint">({f['website_opt']})</span></label>
        <select id="f-budget" name="budget">{budgets}</select>
      </div>
      <div class="field col-2">
        <label for="f-message">{f['message']} <span class="req" aria-hidden="true">*</span></label>
        <textarea id="f-message" name="message" rows="5" placeholder="{f['message_ph']}" required></textarea>
        <span class="hint">{f['message_hint']}</span>
        <span class="err" role="alert">{f['err_message']}</span>
      </div>
    </div>
    <div class="hp" aria-hidden="true">
      <label for="_gotcha">Leave this field empty</label>
      <input id="_gotcha" name="_gotcha" type="text" tabindex="-1" autocomplete="off">
    </div>
    <input type="hidden" name="page_url" value="">
    <input type="hidden" name="page_path" value="">
    <input type="hidden" name="referrer" value="">
    <input type="hidden" name="lang" value="">
    <input type="hidden" name="utm_source" value="">
    <input type="hidden" name="utm_medium" value="">
    <input type="hidden" name="utm_campaign" value="">
    <input type="hidden" name="utm_term" value="">
    <input type="hidden" name="utm_content" value="">
    <div class="form-foot">
      <button class="btn btn-primary" type="submit">{f['submit']} {ARROW}</button>
      <p class="form-note">{f['note']}</p>
    </div>
    <p class="form-status" id="formStatus" role="status" aria-live="polite"></p>
  </form>
</div>"""


def work_cards(C, items, cls="four", lang="en"):
    out = []
    for it in items:
        p = C["projects"][it["key"]]
        cta_map = {"case": ("cta_case", f'/work/{it["key"]}/' if lang == "en" else f'/work/{it["key"]}/ar/'),
                   "gallery": ("cta_gallery", it["href"]),
                   "app": ("cta_app", it["href"])}
        cta_key, href = cta_map[p["cta"]]
        label = C["work"][cta_key]
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        if it.get("app"):
            out.append(f"""<a class="card app" href="{href}"{ext} data-reveal>
      <span class="body">
        <span class="app-head">
          <img class="app-icon" src="{it['img']}" alt="{p['title']} app icon" loading="lazy" decoding="async">
          <span><span class="cat">{C['work']['groups'][it['cat']]['label']}</span><h3>{p['title']}</h3></span>
        </span>
        <p>{p['desc']}</p>
        <span class="case">{label} <span aria-hidden="true">↗</span><span class="sr-only">{C['common']['new_tab']}</span></span>
      </span>
    </a>""")
            continue
        out.append(f"""<a class="card" href="{href}"{ext} data-reveal>
      <span class="shot"><img src="{it['img']}" alt="{p['title']}" loading="lazy" decoding="async"></span>
      <span class="body">
        <span class="cat">{C['work']['groups'][it['cat']]['label']}</span>
        <h3>{p['title']}</h3>
        <p>{p['desc']}</p>
        <span class="case">{label} {ARROW}</span>
      </span>
    </a>""")
    return f'<div class="cards {cls}">' + "\n".join(out) + "</div>"


def board_cards(C):
    out = []
    for b in __import__("data").BOARDS:
        d = C["boards"][b["key"]]
        if b.get("case"):
            href = f'/work/{b["case"]}/' if C.get("lang") == "en" else f'/work/{b["case"]}/ar/'
            out.append(f"""<a class="card" href="{href}" data-reveal>
      <span class="shot"><img src="{b['cover']}" alt="{b['name']}" loading="lazy" decoding="async"></span>
      <span class="body">
        <span class="cat">{C['work']['groups']['branding']['label']}</span>
        <h3>{b['name']}</h3>
        <p>{d['desc']}</p>
        <span class="case">{C['work']['cta_case']} {ARROW}</span>
      </span>
    </a>""")
            continue
        out.append(f"""<button class="card" type="button" data-board="{b['board']}" data-board-title="{b['name']}" data-board-alt="{b['name']} identity board" data-reveal>
      <span class="shot"><img src="{b['cover']}" alt="{b['name']} logo" loading="lazy" decoding="async"></span>
      <span class="body">
        <span class="cat">{C['work']['groups']['branding']['label']}</span>
        <h3>{b['name']}</h3>
        <p>{d['desc']}</p>
        <span class="case">{C['work']['cta_board']} {ARROW}</span>
      </span>
    </button>""")
    return '<div class="cards four">' + "\n".join(out) + "</div>"


def site_cards(C, lang="en"):
    import data
    out = []
    for s in data.SITES:
        p = C["sites"][s["key"]]
        out.append(f"""<a class="card site" href="{s['href']}" target="_blank" rel="noopener" data-reveal>
      <span class="shot"><img src="{s['img']}" alt="{p['title']}" loading="lazy" decoding="async"></span>
      <span class="body">
        <span class="cat">{C['work']['groups']['sites']['label']}</span>
        <h3>{p['title']}</h3>
        <p>{p['desc']}</p>
        <span class="case">{C['work']['cta_live']} <span aria-hidden="true">↗</span><span class="sr-only">{C['common']['new_tab']}</span></span>
      </span>
    </a>""")
    return '<div class="cards three">' + "\n".join(out) + "</div>"


def film_cards(C, lang="en"):
    import data
    out = []
    for f in data.FILMS:
        p = C["films"][f["key"]]
        vertical = " vertical" if f.get("vertical") else ""
        case = f.get("case")
        case_cta = f'<span class="case"><a class="link" href="{f"/work/{case}/" if C.get("lang") == "en" else f"/work/{case}/ar/"}">{C["work"]["cta_case"]} {ARROW}</a></span>' if case else ""
        if case:
            href = f'/work/{case}/' if C.get("lang") == "en" else f'/work/{case}/ar/'
            title_html = f'<h3><a class="link" href="{href}">{p["title"]} {ARROW}</a></h3>'
        else:
            title_html = f'<h3>{p["title"]}</h3>'
        out.append(f"""<figure class="film{vertical}" data-reveal>
      <video controls playsinline preload="none" poster="{f['poster']}" width="{360 if f.get('vertical') else 640}" height="{640 if f.get('vertical') else 400}" aria-label="{p['title']}">
        <source src="{f['src']}" type="video/mp4">
      </video>
      <figcaption class="meta">
        <span class="cat">{p['client']}</span>
        {title_html}
        <p>{p['desc']}</p>
        <span class="tags"><span>{p['tag']}</span><span>{f['dur']}</span></span>
        {case_cta}
      </figcaption>
    </figure>""")
    return '<div class="films">' + "\n".join(out) + "</div>"


def steps_block(C):
    out = []
    for i, s in enumerate(C["how"]["steps"], 1):
        out.append(f'<div class="step" data-reveal><span class="n">{i:02d}</span><h3>{s["t"]}</h3><p>{s["d"]}</p></div>')
    return '<div class="steps">' + "\n".join(out) + "</div>"


def paths_block(C):
    out = []
    for p in C["paths"]["items"]:
        cls = "path is-primary" if p.get("primary") else "path"
        links = "".join(f'<a href="{l["h"]}">{l["t"]}</a>' for l in p["links"])
        out.append(f"""<article class="{cls}" data-reveal>
      <span class="who">{p['who']}</span>
      <h3>{p['title']}</h3>
      <p>{p['desc']}</p>
      <div class="links">{links}</div>
    </article>""")
    return '<div class="paths">' + "\n".join(out) + "</div>"


def faq_block(items):
    out = []
    for it in items:
        out.append(f'<div class="step" data-reveal><span class="n" aria-hidden="true">?</span><h3>{it["q"]}</h3><p>{it["a"]}</p></div>')
    return '<div class="steps">' + "\n".join(out) + "</div>"


def breadcrumbs(items):
    parts = []
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{href}">{label}</a>')
        else:
            parts.append(f"<span>{label}</span>")
        if i < len(items) - 1:
            parts.append('<span aria-hidden="true">/</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(parts) + "</nav>"


GTM_ID = "GTM-MHPBM5XD"       # his Google tag container; its only GA4 destination is another property
GA4_ID = "G-XELF548B2X"       # the property he chose to keep; the site's single Google tag points here
GOOGLE_TAG = (
    "<!-- Google tag (gtag.js) -->\n"
    '<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA4_ID + '"></script>\n'
    "<script>\n"
    "  window.dataLayer = window.dataLayer || [];\n"
    "  function gtag(){dataLayer.push(arguments);}\n"
    "  gtag('js', new Date());\n"
    "  gtag('config', '" + GA4_ID + "', { anonymize_ip: true });\n"
    "</script>\n"
    "<!-- End Google tag -->"
)


def page(C, *, path, title, desc, body, og="/og-en.png", jsonld=None, noindex=False):
    lang = C["lang"]
    home_base = "/" if lang == "en" else "/ar.html"
    return f"""<!doctype html>
<html lang="{lang}" dir="{C['dir']}" data-theme="dark">
<head>
{head(C, path=path, title=title, desc=desc, og=og, jsonld=jsonld, noindex=noindex)}
</head>
<body>
{nav(C, home_base)}
<main id="main">
{body}
</main>
{footer(C, home_base)}
{board_modal(C)}
<script src="/assets/config.js"></script>
<script src="/assets/site.js?v=20261211b" defer></script>
</body>
</html>
"""
