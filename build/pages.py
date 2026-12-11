# -*- coding: utf-8 -*-
"""Page bodies."""
import data
from render import (ARROW, BASE, board_cards, breadcrumbs, faq_block, film_cards, footer,
                    form, nav, page, paths_block, site_cards, steps_block, work_cards)

SITE_AREAS = ["Egypt", "Saudi Arabia", "United Arab Emirates", "Kuwait", "Qatar"]


def group_head(C, key, count=None, note_key=None):
    g = C["work"]["groups"][key]
    count_html = f'<span class="count">{count}</span>' if count else ""
    note = f'<span class="grp-note">{g["note"]}</span>' if g.get("note") else ""
    return f'<div class="work-group-head" data-reveal><p class="eyebrow">{g["label"]}</p>{note}{count_html}</div>'


def person_ld(C):
    return {
        "@type": "Person",
        "@id": BASE + "/#person",
        "name": "Ahmed Bagoury (Ben Ghazi)",
        "alternateName": "أحمد باجوري",
        "url": BASE + "/",
        "jobTitle": "Business, Brand & Digital Consultant",
        "description": "Independent business, brand and digital consultant in Cairo. Brand strategy and audits, digital products and UX/UI, websites and e-commerce, market research.",
        "image": BASE + "/media/portrait-hero.jpg",
        "address": {"@type": "PostalAddress", "addressLocality": "Cairo", "addressCountry": "EG"},
        "email": "mailto:bagouri.ahmed@gmail.com",
        "knowsLanguage": ["ar", "en"],
        "sameAs": [C["linkedin"], C["behance"], C["instagram"]],
    }


def home_jsonld(C):
    return {"@context": "https://schema.org", "@graph": [
        person_ld(C),
        {
            "@type": "ProfessionalService",
            "@id": BASE + "/#service",
            "name": "Ahmed Bagoury (Ben Ghazi) — Business, Brand & Digital Consultant",
            "url": BASE + "/",
            "image": BASE + "/og-en.png",
            "provider": {"@id": BASE + "/#person"},
            "areaServed": SITE_AREAS,
            "availableLanguage": ["Arabic", "English"],
            "serviceType": ["Brand strategy", "Brand audit", "Market research", "Product strategy",
                            "UX/UI design", "Website development", "E-commerce", "Creative direction"],
            "email": "bagouri.ahmed@gmail.com",
        },
        {
            "@type": "WebSite",
            "@id": BASE + "/#website",
            "url": BASE + "/",
            "name": "Ahmed Bagoury (Ben Ghazi)",
            "inLanguage": ["en", "ar"],
            "publisher": {"@id": BASE + "/#person"},
        },
    ]}


def brand_set(decorative):
    out = []
    for b in data.BRANDS:
        cls = ' tile-%s' % b["tile"] if b.get("tile") else ""
        alt = "" if decorative else b["name"]
        if b.get("img_light"):
            art = ('<img class="lg-w" src="%s" alt="%s" height="%d" style="--h:%dpx" loading="eager" decoding="async">'
                   '<img class="lg-k" src="%s" alt="%s" height="%d" style="--h:%dpx" loading="eager" decoding="async">'
                   % (b["img"], alt, b["h"], b["h"], b["img_light"], alt, b["h"], b["h"]))
        else:
            art = ('<img src="%s" alt="%s" height="%d" style="--h:%dpx" loading="eager" decoding="async">'
                   % (b["img"], alt, b["h"], b["h"]))
        out.append('<span class="logo%s">%s</span>' % (cls, art))
    return "".join(out)


def grometrix_section(C):
    """Software section. The three frames hold sample-report screens: the verdict
    runs wide, then two supporting screens side by side. Each frame crops with
    object-fit:cover and its own --gx-pos so the text stays legible on a phone
    instead of shrinking to nothing."""
    g = C["grometrix"]
    pts = "".join(f"<li>{x}</li>" for x in g["points"])
    shots = []
    shots.append(
        f'<figure class="gx-slot gx-slot-lead gx-1"><img src="{g["shots"][0]["src"]}" '
        f'width="{g["shots"][0]["w"]}" height="{g["shots"][0]["h"]}" alt="{g["shots"][0]["alt"]}" '
        f'loading="lazy" decoding="async"></figure>')
    for i, shot in enumerate(g["shots"][1:], start=2):
        shots.append(
            f'<figure class="gx-slot gx-{i}"><img src="{shot["src"]}" width="{shot["w"]}" height="{shot["h"]}" '
            f'alt="{shot["alt"]}" loading="lazy" decoding="async"></figure>')
    return f"""<section class="sec gx" id="grometrix">
  <div class="shell shell-wide">
    <div class="sec-head" data-reveal>
      <div>
        <p class="eyebrow">{g['eyebrow']}</p>
        <h2>{g['h2']}</h2>
      </div>
      <p class="sec-head-copy">{g['lead']}</p>
    </div>
    <ul class="gx-points" data-reveal>{pts}</ul>
    <div class="gx-gallery" data-reveal>
      {''.join(shots)}
    </div>
  </div>
</section>
"""


def home(C):
    h = C["hero"]
    meta = "".join(f"<li>{m}</li>" for m in h["meta"])
    help_items = []
    for it in C["help"]["items"]:
        chips = "".join(f"<li>{x}</li>" for x in it["list"])
        second = ""
        if it.get("link2"):
            second = f'<a class="link" href="{it["link2"]}">{it["link2_label"]} {ARROW}</a>'
        help_items.append(f"""<article class="pillar" data-reveal>
      <span class="pillar-num">{it['n']}</span>
      <div class="pillar-main"><h3>{it['title']}</h3><p class="value">{it['value']}</p></div>
      <div class="pillar-side"><ul>{chips}</ul><div class="pillar-links"><a class="link" href="{it['link']}">{it['link_label']} {ARROW}</a>{second}</div></div>
    </article>""")

    by_cat = {}
    for p in data.PROJECTS:
        by_cat.setdefault(p["cat"], []).append(p)

    work_html = group_head(C, "branding", C["work"]["count_label"].format(n=len(data.BOARDS))) + board_cards(C)
    work_html += group_head(C, "uxui", C["work"]["count_label"].format(n=len(by_cat["uxui"]))) + work_cards(C, by_cat["uxui"], "three", C["lang"])
    work_html += group_head(C, "apps", C["work"]["count_label"].format(n=len(by_cat["apps"]))) + work_cards(C, by_cat["apps"], "four", C["lang"])

    ab = C["about"]
    facts = "".join(f'<div class="fact"><dt>{f["k"]}</dt><dd>{f["v"]}</dd></div>' for f in ab["facts"])
    ct = C["contact"]

    return f"""<section class="hero">
  <div class="shell hero-grid">
    <div class="hero-copy">
      <p class="kicker"><span class="dot" aria-hidden="true"></span>{h['kicker']}</p>
      <h1>{h['h1']}</h1>
      <p class="hero-lead">{h['lead']}</p>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="#contact">{h['cta1']} {ARROW}</a>
        <a class="btn btn-ghost btn-lg" href="#work">{h['cta2']}</a>
      </div>
      <p class="cap-line">{h['cap']}</p>
      <ul class="hero-meta">{meta}</ul>
    </div>
    <figure class="hero-media" data-reveal>
      <div class="frame"><img src="{C['portrait']}" alt="{h['portrait_alt']}" width="862" height="1152" fetchpriority="high" decoding="async"></div>
      <figcaption class="plate"><b>{h['plate_name']}</b><span>{h['plate_role']}</span></figcaption>
    </figure>
  </div>
</section>

<section class="trust" aria-label="{C['trust']['label']}">
  <div class="shell trust-in">
    <p class="trust-lbl">{C['trust']['label']}</p>
    <div class="marquee">
      <div class="track">
        <div class="set">{brand_set(False)}</div>
        <div class="set" aria-hidden="true">{brand_set(True)}</div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="help">
  <div class="shell">
    <div class="sec-head" data-reveal>
      <div>
        <p class="eyebrow">{C['help']['eyebrow']}</p>
        <h2>{C['help']['h2']}</h2>
      </div>
      <p class="sec-head-copy">{C['help']['intro']}</p>
    </div>
    <div class="pillars">
      {''.join(help_items)}
    </div>
  </div>
</section>

<section class="sec" id="work">
  <div class="shell shell-wide">
    <div class="sec-head" data-reveal>
      <div>
        <p class="eyebrow">{C['work']['eyebrow']}</p>
        <h2>{C['work']['h2']}</h2>
      </div>
      <p class="sec-head-copy">{C['work']['intro']}</p>
    </div>
    {work_html}
    {group_head(C, "sites", C["work"]["count_label"].format(n=len(data.SITES)))}
    {site_cards(C)}
    {group_head(C, "films", C["work"]["count_label"].format(n=len(data.FILMS)))}
    {film_cards(C)}
  </div>
</section>

{grometrix_section(C)}

<section class="sec" id="how">
  <div class="shell">
    <div class="sec-head" data-reveal>
      <div>
        <p class="eyebrow">{C['how']['eyebrow']}</p>
        <h2>{C['how']['h2']}</h2>
      </div>
      <p class="sec-head-copy">{C['how']['intro']}</p>
    </div>
    {steps_block(C)}
  </div>
</section>

<section class="sec" id="paths">
  <div class="shell">
    <div class="sec-head" data-reveal>
      <div>
        <p class="eyebrow">{C['paths']['eyebrow']}</p>
        <h2>{C['paths']['h2']}</h2>
      </div>
    </div>
    {paths_block(C)}
  </div>
</section>

<section class="sec" id="about">
  <div class="shell">
    <div class="about-grid">
      <figure class="about-photo" data-reveal>
        <img src="{C['portrait_about']}" alt="{C['name']}" width="700" height="875" loading="lazy" decoding="async">
      </figure>
      <div class="about-copy" data-reveal>
        <p class="eyebrow">{ab['eyebrow']}</p>
        <h2>{ab['h2']}</h2>
        <p style="margin-top:1.2rem">{ab['p1']}</p>
        <blockquote class="pull">{ab['pull']}</blockquote>
        <p>{ab['p2']}</p>
        <dl class="facts">{facts}</dl>
        <p style="margin-top:1.6rem">
          <a class="link" href="{C['linkedin']}" target="_blank" rel="noopener">LinkedIn <span aria-hidden="true">↗</span></a>
          &nbsp;&nbsp;
          <a class="link" href="{C['behance']}" target="_blank" rel="noopener">Behance <span aria-hidden="true">↗</span></a>
        </p>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="contact">
  <div class="shell">
    <div class="contact-grid">
      <div class="contact-copy" data-reveal>
        <p class="eyebrow">{ct['eyebrow']}</p>
        <h2>{ct['h2']}</h2>
        <p class="lead">{ct['lead']}</p>
        <div class="contact-list">
          <a href="{C['whatsapp']}" target="_blank" rel="noopener">
            <span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 11.5a8 8 0 0 1-11.9 7L4 20l1.6-3.9A8 8 0 1 1 20 11.5z"/></svg></span>
            <span>{ct['wa_label']}<small>{ct['wa_note']}</small></span>
          </a>
          <a href="mailto:{C['email']}">
            <span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/></svg></span>
            <span>{ct['email_label']}<small>{C['email']}</small></span>
          </a>
          <a href="{C['linkedin']}" target="_blank" rel="noopener">
            <span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-.95 1.83-1.95 3.77-1.95 4.03 0 4.78 2.5 4.78 5.75V21h-4v-5.6c0-1.34-.02-3.06-1.9-3.06-1.9 0-2.2 1.45-2.2 2.96V21H9z"/></svg></span>
            <span>{ct['linkedin_label']}<small>linkedin.com/in/ahmedbagoury</small></span>
          </a>
        </div>
      </div>
      {form(C)}
    </div>
  </div>
</section>
"""


def landing_jsonld(C, slug):
    L = C["landings"][slug]
    path = f"/{slug}/" if C["lang"] == "en" else f"/{slug}/ar/"
    faq = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
        for f in L["faq"]]}
    crumb = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": C["common"]["home"], "item": BASE + ("/" if C["lang"] == "en" else "/ar.html")},
        {"@type": "ListItem", "position": 2, "name": L["nav_label"], "item": BASE + path},
    ]}
    svc = {"@type": "Service", "name": L["kicker"], "description": L["desc"],
           "provider": {"@id": BASE + "/#person"}, "areaServed": SITE_AREAS,
           "url": BASE + path}
    return {"@context": "https://schema.org", "@graph": [svc, crumb, faq, person_ld(C)]}


def case_jsonld(C, slug):
    K = C["cases"][slug]
    path = f"/work/{slug}/" if C["lang"] == "en" else f"/work/{slug}/ar/"
    crumb = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": C["common"]["home"], "item": BASE + ("/" if C["lang"] == "en" else "/ar.html")},
        {"@type": "ListItem", "position": 2, "name": C["work"]["eyebrow"], "item": BASE + ("/#work" if C["lang"] == "en" else "/ar.html#work")},
        {"@type": "ListItem", "position": 3, "name": K["meta"][0]["v"], "item": BASE + path},
    ]}
    work = {"@type": "CreativeWork", "name": K["h1"], "description": K["desc"],
            "about": K["kicker"], "creator": {"@id": BASE + "/#person"},
            "url": BASE + path, "inLanguage": C["locale"].replace("_", "-")}
    return {"@context": "https://schema.org", "@graph": [work, crumb, person_ld(C)]}


def inquiry_jsonld(C):
    I = C["inquiry"]
    path = "/inquiry/" if C["lang"] == "en" else "/inquiry/ar/"
    crumb = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": C["common"]["home"], "item": BASE + ("/" if C["lang"] == "en" else "/ar.html")},
        {"@type": "ListItem", "position": 2, "name": I["kicker"], "item": BASE + path},
    ]}
    page = {"@type": "ContactPage", "name": I["h1"], "description": I["desc"],
            "url": BASE + path, "about": {"@id": BASE + "/#person"},
            "inLanguage": C["locale"].replace("_", "-")}
    return {"@context": "https://schema.org", "@graph": [page, crumb, person_ld(C)]}


def landing(C, slug):
    L = C["landings"][slug]
    home_base = "/" if C["lang"] == "en" else "/ar.html"
    signals = "".join(f"<div><h3>{s}</h3></div>" for s in L["signals"])
    offer = "".join(f'<article data-reveal><h3>{o["t"]}</h3><p>{o["d"]}</p></article>' for o in L["offer"])
    proof = L["proof"]
    if proof["kind"] == "boards":
        proof_html = board_cards(C)
    elif proof["kind"] == "sites":
        proof_html = site_cards(C)
    else:
        items = [p for p in data.PROJECTS if p["key"] in proof["keys"]]
        proof_html = work_cards(C, items, "three", C["lang"])

    return f"""<section class="page-hero">
  <div class="shell">
    {breadcrumbs([(C['common']['home'], home_base), (L['nav_label'], None)])}
    <p class="eyebrow">{L['kicker']}</p>
    <h1>{L['h1']}</h1>
    <p class="lead">{L['lead']}</p>
    <div class="hero-actions">
      <a class="btn btn-primary btn-lg" href="{home_base}#contact">{L['cta_title'] if False else C['contact']['cta_primary']} {ARROW}</a>
      <a class="btn btn-ghost btn-lg" href="{home_base}#work">{C['hero']['cta2']}</a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="shell two-col">
    <div data-reveal>
      <p class="eyebrow">{L['signals_title']}</p>
      <h2>{L['offer_title']}</h2>
    </div>
    <div>
      <div class="lede-list" data-reveal>{signals}</div>
      <p style="margin-top:1.4rem;color:var(--muted)">{L['offer_intro']}</p>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="shell">
    <div class="deliver">{offer}</div>
  </div>
</section>

<section class="sec-tight" style="border-block:1px solid var(--line);background:var(--bg-2)">
  <div class="shell">
    <div class="sec-head" style="margin-bottom:1.4rem">
      <div><p class="eyebrow">{L['proof_title']}</p></div>
      <p class="sec-head-copy">{L['proof_note']}</p>
    </div>
    {proof_html}
  </div>
</section>

<section class="sec">
  <div class="shell">
    <div class="sec-head" data-reveal>
      <div><p class="eyebrow">{L['process_title']}</p><h2>{C['how']['h2']}</h2></div>
      <p class="sec-head-copy">{C['how']['intro']}</p>
    </div>
    {steps_block(C)}
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="shell">
    <div class="sec-head" data-reveal><div><p class="eyebrow">FAQ</p></div></div>
    {faq_block(L['faq'])}
  </div>
</section>

<section class="sec" id="contact">
  <div class="shell">
    <div class="contact-grid">
      <div class="contact-copy" data-reveal>
        <p class="eyebrow">{C['contact']['eyebrow']}</p>
        <h2>{L['cta_title']}</h2>
        <p class="lead">{L['cta_lead']}</p>
        <div class="contact-list">
          <a href="{C['whatsapp']}" target="_blank" rel="noopener">
            <span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 11.5a8 8 0 0 1-11.9 7L4 20l1.6-3.9A8 8 0 1 1 20 11.5z"/></svg></span>
            <span>{C['contact']['wa_label']}<small>{C['contact']['wa_note']}</small></span>
          </a>
          <a href="mailto:{C['email']}">
            <span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/></svg></span>
            <span>{C['contact']['email_label']}<small>{C['email']}</small></span>
          </a>
        </div>
      </div>
      {form(C)}
    </div>
  </div>
</section>
"""


def videos_html(videos):
    two = " two" if len(videos) > 1 else ""
    out = []
    for v in videos:
        cap = f'<figcaption>{v["caption"]}</figcaption>' if v.get("caption") else ""
        label = f' aria-label="{v["caption"]}"' if v.get("caption") else ""
        out.append(f'''<figure class="cs-video{" vertical" if v.get("vertical") else ""}">
      <video controls playsinline preload="none" poster="{v['poster']}" width="{v.get('w', 640)}" height="{v.get('h', 400)}"{label}>
        <source src="{v['src']}" type="video/mp4">
      </video>{cap}
    </figure>''')
    return f'<div class="cs-videos{two}">' + "\n".join(out) + "</div>"


def gallery_html(images):
    out = []
    for im in images:
        out.append(f'''<figure><img src="{im['src']}" alt="{im['alt']}" width="{im['w']}" height="{im['h']}" loading="lazy" decoding="async"></figure>''')
    return '<div class="cs-gallery">' + "\n".join(out) + "</div>"


def docs_html(docs):
    out = []
    for d in docs:
        cls = "cs-doc small" if d.get("small") else "cs-doc"
        out.append(f'''<figure class="{cls}">
      <button class="doc-open" type="button" data-board="{d['src']}" data-board-title="{d['label']}" data-board-alt="{d['alt']}" aria-label="{d['label']}">
        <img src="{d['src']}" alt="{d['alt']}" width="{d['w']}" height="{d['h']}" loading="lazy" decoding="async">
      </button>
      <figcaption><b>{d['label']}</b><span>{d['note']} <span class="zoom" aria-hidden="true">⤢</span></span></figcaption>
    </figure>''')
    return '<div class="cs-docs">' + "\n".join(out) + "</div>"


def case(C, slug):
    K = C["cases"][slug]
    home_base = "/" if C["lang"] == "en" else "/ar.html"
    meta = "".join(f'<div><dt>{m["k"]}</dt><dd>{m["v"]}</dd></div>' for m in K["meta"])
    toc = "".join(f'<a href="#{s["id"]}">{s["h"]}</a>' for s in K["sections"])
    secs = []
    for s in K["sections"]:
        body = "".join(f"<p>{p}</p>" for p in s.get("body", []))
        if s.get("list"):
            body += '<ul class="dots">' + "".join(f"<li>{x}</li>" for x in s["list"]) + "</ul>"
        if s.get("link"):
            ext = ' target="_blank" rel="noopener"' if s["link"]["h"].startswith("http") else ""
            body += f'<p style="margin-top:1.1rem"><a class="link" href="{s["link"]["h"]}"{ext}>{s["link"]["t"]} {ARROW}</a></p>'
        if s.get("videos"):
            body += videos_html(s["videos"])
        if s.get("gallery"):
            body += gallery_html(s["gallery"])
        if s.get("docs"):
            body += docs_html(s["docs"])
        secs.append(f'<section class="cs-sec" id="{s["id"]}"><h2>{s["h"]}</h2>{body}</section>')

    others = [(sl, K2) for sl, K2 in C["cases"].items() if sl != slug]
    more = "".join(
        f'<li><a class="link" href="/work/{sl}/{"" if C["lang"] == "en" else "ar/"}">{K2["meta"][0]["v"]} <span style="color:var(--muted)">· {K2["kicker"]}</span> {ARROW}</a></li>'
        for sl, K2 in others)

    return f"""<section class="page-hero">
  <div class="shell">
    {breadcrumbs([(C['common']['home'], home_base), (C['work']['eyebrow'], home_base + '#work'), (K['meta'][0]['v'], None)])}
    <p class="eyebrow">{K['kicker']}</p>
    <h1>{K['h1']}</h1>
    <p class="lead">{K['lead']}</p>
    <dl class="cs-meta">{meta}</dl>
  </div>
</section>

<section class="sec">
  <div class="shell cs-body">
    <nav class="cs-toc" aria-label="Sections">{toc}</nav>
    <div>{''.join(secs)}</div>
  </div>
</section>

<section class="sec-tight" style="border-top:1px solid var(--line)">
  <div class="shell">
    <p class="eyebrow">{C['common']['more_work']}</p>
    <ul class="dots more-list">{more}</ul>
  </div>
</section>

<section class="sec-tight" style="border-top:1px solid var(--line);background:var(--bg-2)">
  <div class="shell">
    <div class="two-col">
      <div><p class="eyebrow">{C['contact']['eyebrow']}</p><h2>{C['contact']['h2']}</h2></div>
      <div>
        <p style="margin-bottom:1.2rem">{C['contact']['lead']}</p>
        <a class="btn btn-primary" href="{home_base}#contact">{C['contact']['cta_primary']} {ARROW}</a>
      </div>
    </div>
  </div>
</section>
"""


def inquiry(C):
    I = C["inquiry"]
    home_base = "/" if C["lang"] == "en" else "/ar.html"
    aside = "".join(f'<li><span class="tick" aria-hidden="true">→</span><span>{x}</span></li>' for x in I["aside"])
    return f"""<section class="page-hero">
  <div class="shell">
    {breadcrumbs([(C['common']['home'], home_base), (I['kicker'], None)])}
    <p class="eyebrow">{I['kicker']}</p>
    <h1>{I['h1']}</h1>
    <p class="lead">{I['lead']}</p>
  </div>
</section>

<section class="sec">
  <div class="shell inq-grid">
    <div data-reveal>
      <h2 style="font-size:1.2rem">{I['aside_title']}</h2>
      <ul class="trust-list">{aside}</ul>
      <p style="margin-top:1.6rem;color:var(--muted);font-size:.92rem">{I['aside_note']}</p>
      <div style="margin-top:1.2rem;display:flex;gap:.6rem;flex-wrap:wrap">
        <a class="btn btn-wa" href="{C['whatsapp']}" target="_blank" rel="noopener">{C['contact']['wa_label']}</a>
        <a class="btn btn-ghost" href="{C['linkedin']}" target="_blank" rel="noopener">LinkedIn</a>
      </div>
      <hr class="hr" style="margin-block:2rem">
      <h2 style="font-size:1.05rem">{I['aside_alt_title']}</h2>
      <p style="margin-top:.5rem;color:var(--muted);font-size:.92rem">{I['aside_alt']}</p>
    </div>
    {form(C)}
  </div>
</section>
"""


def notfound(C):
    N = C["notfound"]
    home_base = "/" if C["lang"] == "en" else "/ar.html"
    return f"""<section class="err-page">
  <div class="shell">
    <p class="eyebrow">{N['kicker']}</p>
    <h1>{N['h1']}</h1>
    <p class="lead" style="margin-top:1rem;max-width:48ch">{N['lead']}</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{home_base}">{N['cta1']} {ARROW}</a>
      <a class="btn btn-ghost" href="/inquiry/{'ar/' if C['lang'] == 'ar' else ''}">{N['cta2']}</a>
    </div>
  </div>
</section>
"""
