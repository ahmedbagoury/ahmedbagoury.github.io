# -*- coding: utf-8 -*-
"""Language-neutral facts about the work.

Everything here comes from what is already published on ahmedbagoury.github.io
(project names, one-line descriptions, roles, live links, gallery links).
Nothing is invented. Bilingual strings live in content_en.py / content_ar.py.
"""

BRANDS = [
    {"name": "IBM", "img": "/media/logo-ibm.png", "h": 40, "fix": "dim"},
    {"name": "Mimic Network", "img": "/media/logo-mimic.png", "fix": "light", "h": 30},
    {"name": "King's College Hospital London", "img": "/media/logo-kch.png", "fix": "light", "h": 38},
    {"name": "Botit", "img": "/media/logo-botit.png", "fix": "light", "h": 30},
    {"name": "Nile Motors", "img": "/media/logo-nile-motors.png", "fix": "light", "h": 44},
    {"name": "Americana", "img": "/media/logo-americana.svg", "h": 40, "fix": "light"},
    {"name": "KFC", "img": "/media/logo-kfc.png", "h": 42, "fix": "light"},
    {"name": "TGI Fridays", "img": "/media/logo-tgi-fridays.png", "h": 52, "fix": "light"},
    {"name": "Foods", "img": "/media/logo-foods.png", "fix": "light", "h": 38},
    {"name": "Oloufana Productions", "img": "/media/logo-oloufana.png", "h": 42},
    {"name": "Raha", "img": "/media/logo-raha.png", "fix": "light", "h": 48},
    {"name": "AMP Suspension", "img": "/media/logo-amp.png", "fix": "light", "h": 28},
    {"name": "Paar- und Familienberatung Rheintal", "img": "/media/logo-paar.png", "h": 34},
    {"name": "Chicken Tikka", "img": "/media/logo-chicken-tikka.svg", "h": 40},
]

# Branding boards: click opens the full board in the overlay.
BOARDS = [
    {"key": "oloufana", "name": "Oloufana Productions", "cover": "/media/brand-oloufana-cover.jpg",
     "board": "/media/brand-oloufana.jpg", "cat": "branding"},
    {"key": "amp", "name": "AMP Suspension", "cover": "/media/brand-amp-cover.jpg",
     "board": "/media/brand-amp.jpg", "cat": "branding"},
    {"key": "talatasher", "name": "Talatasher 13", "cover": "/media/brand-talatasher-cover.jpg",
     "board": "/media/brand-talatasher.jpg", "cat": "branding"},
    {"key": "raha", "name": "Raha", "cover": "/media/brand-raha-cover.jpg",
     "board": "/media/brand-raha.jpg", "cat": "branding"},
]

# Digital products / UX / e-commerce / apps: each links out to the gallery or store page.
PROJECTS = [
    {"key": "botit", "cat": "uxui", "img": "/media/work-botit.jpg",
     "href": "https://www.behance.net/gallery/214978153/Botit-AI-Chatbot-for-Smarter-Shopping",
     "case": "botit"},
    {"key": "evershop", "cat": "apps", "img": "/media/work-evershop.jpg", "app": True,
     "href": "https://apps.apple.com/eg/app/evershop/id6472175152", "case": None},
    {"key": "almanam", "cat": "apps", "img": "/media/work-almanam.jpg", "app": True,
     "href": "https://apps.apple.com/eg/app/%D8%A7%D9%84%D9%85%D9%86%D8%A7%D9%85-%D9%84%D8%AA%D9%81%D8%B3%D9%8A%D8%B1-%D8%A7%D9%84%D8%A3%D8%AD%D9%84%D8%A7%D9%85/id1530219895", "case": None},
    {"key": "lokal", "cat": "uxui", "img": "/media/work-lokal.jpg",
     "href": "https://www.behance.net/gallery/215221617/LokalFood-ordering-website", "case": "lokal"},
    {"key": "dukkanify", "cat": "uxui", "img": "/media/work-dukkanify.jpg",
     "href": "https://www.behance.net/gallery/215126067/Dukkanify-E-Commerce-Web-UI-Template", "case": None},
    {"key": "qasr", "cat": "apps", "img": "/media/work-qasr.jpg", "app": True,
     "href": "https://apps.apple.com/eg/app/qasralawani-%D9%82%D8%B5%D8%B1-%D8%A7%D9%84%D8%A3%D9%88%D8%A7%D9%86%D9%8A/id1378214334", "case": None},
    {"key": "portarage", "cat": "apps", "img": "/media/work-portarage.jpg", "app": True,
     "href": "https://apps.apple.com/eg/app/portarage/id1090856040", "case": None},
]

# Live websites (own row, "Live preview" CTA).
SITES = [
    {"key": "oloufana-site", "img": "/media/site-oloufana.jpg", "href": "https://oloufanaproductions.com/"},
    {"key": "durrat", "img": "/media/site-durrat.jpg", "href": "https://dalzmrd.sa/"},
    {"key": "energie", "img": "/media/site-energie-atem.jpg", "href": "https://energie-atem.ch/"},
    {"key": "powercontrol", "img": "/media/site-powercontrol.jpg", "href": "https://powercontrol-eg.com/"},
    {"key": "powercontrol-store", "img": "/media/site-powercontrol-store.jpg", "href": "https://powercontrolstore.com/"},
    {"key": "kitchique", "img": "/media/site-kitchique.jpg", "href": "https://kitchique-eg.com/"},
]

# Creative production: self-hosted films.
FILMS = [
    {"key": "tgi", "src": "/media/tgi-fridays-testimonials.mp4", "poster": "/media/poster-tgi.jpg",
     "ratio": "16/10", "dur": "3:38", "case": "tgi-fridays"},
    {"key": "fish", "src": "/media/fish-market-testimonials.mp4", "poster": "/media/poster-fish-market.jpg",
     "ratio": "16/10", "dur": "3:48"},
    {"key": "kfc", "src": "/media/kfc-branch-opening.mp4", "poster": "/media/poster-kfc.jpg",
     "ratio": "16/10", "dur": "0:41"},
    {"key": "skoda", "src": "/media/nile-motors-skoda-kodiak-ad.mp4", "poster": "/media/poster-skoda.jpg",
     "ratio": "9/13", "dur": "0:36", "vertical": True, "case": "nile-motors"},
    {"key": "mercedes", "src": "/media/nile-motors-mercedes-c180-premium-ad.mp4", "poster": "/media/poster-mercedes.jpg",
     "ratio": "9/13", "dur": "0:24", "vertical": True, "case": "nile-motors"},
]
