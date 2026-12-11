#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static site builder.

    python3 build.py

Reads build/content_en.py + build/content_ar.py + build/data.py and writes the
finished HTML into the repository root. Output is plain static files — no
runtime dependency, nothing to install on GitHub Pages.
"""
import copy
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "build"))

import data  # noqa: E402
import pages  # noqa: E402
import render  # noqa: E402
import content_en  # noqa: E402
import content_ar  # noqa: E402

BASE = render.BASE
LANDS = ["brand-strategy", "digital-products", "web-development", "business-research"]
CASES = ["botit", "lokal", "tgi-fridays", "nile-motors", "dukkanify"]


def out_path(url):
    """URL path -> file path relative to the repository root."""
    if url.endswith("/"):
        return url.strip("/") + "/index.html" if url.strip("/") else "index.html"
    return url.lstrip("/")


def build_lang(mod, other_mod):
    C = copy.deepcopy(mod.SITE)
    pages_written = []
    lang = C["lang"]
    ar = lang == "ar"
    og = "/og-ar.png" if ar else "/og-en.png"

    def alt(slug_pair):
        return slug_pair

    def write(url, html):
        rel = out_path(url)
        full = os.path.join(HERE, rel)
        os.makedirs(os.path.dirname(full) or HERE, exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(html)
        pages_written.append(url)

    # ---- home
    home_url = "/ar.html" if ar else "/"
    C["alt_path"] = "/" if ar else "/ar.html"
    C["nav"]["lang_url"] = "/" if ar else "/ar.html"
    title = "أحمد باجوري (Ben Ghazi) · استشاري أعمال وعلامة تجارية ورقمية" if ar else "Ahmed Bagoury (Ben Ghazi) · Business, Brand & Digital Consultant"
    desc = ("أحمد باجوري (Ben Ghazi)، استشاري أعمال وعلامة تجارية ورقمية في القاهرة. استراتيجية العلامة وتدقيقها، والمنتجات الرقمية وتجربة المستخدم، والمواقع والتجارة الإلكترونية، وبحث السوق — في مصر والخليج، بالعربية والإنجليزية."
            if ar else
            "Ahmed Bagoury (Ben Ghazi) is an independent business, brand and digital consultant in Cairo. Brand strategy and audits, digital products and UX/UI, websites and e-commerce, and market research for companies across Egypt and the Gulf.")
    write(home_url, render.page(C, path=home_url, title=title, desc=desc, body=pages.home(C), og=og,
                                jsonld=pages.home_jsonld(C)))

    # ---- landing pages
    for slug in LANDS:
        L = C["landings"][slug]
        url = f"/{slug}/ar/" if ar else f"/{slug}/"
        C["alt_path"] = f"/{slug}/" if ar else f"/{slug}/ar/"
        C["nav"]["lang_url"] = C["alt_path"]
        write(url, render.page(C, path=url, title=L["title"], desc=L["desc"], body=pages.landing(C, slug),
                               og=og, jsonld=pages.landing_jsonld(C, slug)))

    # ---- case studies
    for slug in CASES:
        K = C["cases"][slug]
        url = f"/work/{slug}/ar/" if ar else f"/work/{slug}/"
        C["alt_path"] = f"/work/{slug}/" if ar else f"/work/{slug}/ar/"
        C["nav"]["lang_url"] = C["alt_path"]
        write(url, render.page(C, path=url, title=K["title"], desc=K["desc"], body=pages.case(C, slug),
                               og=og, jsonld=pages.case_jsonld(C, slug)))

    # ---- inquiry
    I = C["inquiry"]
    url = "/inquiry/ar/" if ar else "/inquiry/"
    C["alt_path"] = "/inquiry/" if ar else "/inquiry/ar/"
    C["nav"]["lang_url"] = C["alt_path"]
    write(url, render.page(C, path=url, title=I["title"], desc=I["desc"], body=pages.inquiry(C), og=og,
                           jsonld=pages.inquiry_jsonld(C)))

    return C, pages_written


def main():
    en_C, en_pages = build_lang(content_en, content_ar)
    ar_C, ar_pages = build_lang(content_ar, content_en)

    # ---- 404 (English shell, links to both languages)
    C = copy.deepcopy(content_en.SITE)
    C["alt_path"] = "/"
    C["nav"]["lang_url"] = "/ar.html"
    N = C["notfound"]
    html = render.page(C, path="/404.html", title=N["title"], desc=N["desc"], body=pages.notfound(C), noindex=True)
    html = html.replace('</main>', '<p style="text-align:center;padding-bottom:2rem"><a class="link" href="/ar.html" lang="ar">العربية</a></p>\n</main>')
    with open(os.path.join(HERE, "404.html"), "w", encoding="utf-8") as fh:
        fh.write(html)

    # ---- sitemap
    pairs = [("/", "/ar.html")]
    for slug in LANDS:
        pairs.append((f"/{slug}/", f"/{slug}/ar/"))
    for slug in CASES:
        pairs.append((f"/work/{slug}/", f"/work/{slug}/ar/"))
    pairs.append(("/inquiry/", "/inquiry/ar/"))
    urls = []
    for en_url, ar_url in pairs:
        for u, alt in ((en_url, ar_url), (ar_url, en_url)):
            urls.append(
                f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>2026-12-10</lastmod>\n"
                f"    <xhtml:link rel=\"alternate\" hreflang=\"en\" href=\"{BASE}{en_url}\"/>\n"
                f"    <xhtml:link rel=\"alternate\" hreflang=\"ar\" href=\"{BASE}{ar_url}\"/>\n"
                f"    <changefreq>monthly</changefreq>\n  </url>"
            )
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sitemap)

    with open(os.path.join(HERE, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

    # ---- config (the only file to edit when IDs arrive)
    if not os.path.exists(os.path.join(HERE, "assets/config.js")):
        with open(os.path.join(HERE, "assets/config.js"), "w", encoding="utf-8") as fh:
            fh.write(CONFIG_JS)

    print("pages written:", len(en_pages) + len(ar_pages) + 1)
    for p in en_pages + ar_pages:
        print("  ", p)


CONFIG_JS = """/* ==========================================================================
   Site configuration — the only file you need to edit for integrations.
   Leave a value empty ("") and that feature stays switched off, cleanly.
   ========================================================================== */
window.SITE_CONFIG = {
  /* Where the project inquiry form posts. Paste the endpoint of a free
     Formspree form (https://formspree.io -> New form -> copy the endpoint,
     it looks like https://formspree.io/f/abcdwxyz).
     Until this is filled in, the form opens the visitor's email app with the
     inquiry pre-filled and addressed to contactEmail, so no lead is lost. */
  formEndpoint: "",

  /* Google Analytics 4 measurement ID, e.g. "G-XXXXXXXXXX". */
  ga4: "",

  /* Microsoft Clarity project ID, e.g. "abcdefghij". */
  clarity: "",

  /* Where mailto fallbacks go. */
  contactEmail: "bagouri.ahmed@gmail.com"
};
"""


if __name__ == "__main__":
    main()
