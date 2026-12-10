# -*- coding: utf-8 -*-
"""Language-neutral facts about the work.

Everything here comes from what is already published on ahmedbagoury.github.io
(project names, one-line descriptions, roles, live links, gallery links).
Nothing is invented. Bilingual strings live in content_en.py / content_ar.py.
"""

BRANDS = [
    # img is the file that actually holds each brand's own artwork.
    {"name": "IBM", "img": "/media/logo-americana.svg", "h": 34, "tile": "light"},
    {"name": "Mimic Network", "img": "/media/logo-ibm.png", "h": 30},
    {"name": "King's College Hospital London", "img": "/media/logo-kings-tile.png", "h": 38},
    {"name": "Botit", "img": "/media/logo-kch.png", "h": 36},
    {"name": "Nile Motors", "img": "/media/logo-nile-mark.png", "h": 38},
    {"name": "Americana", "img": "/media/logo-nile-motors.png", "h": 40},
    {"name": "KFC", "img": "/media/logo-kfc-official.png", "h": 32},
    {"name": "TGI Fridays", "img": "/media/logo-tgif-box.png", "h": 34},
    {"name": "Foods", "img": "/media/logo-tgi-fridays.png", "h": 40},
    {"name": "Oloufana Productions", "img": "/media/logo-foods.png", "h": 27},
    {"name": "Raha", "img": "/media/logo-oloufana.png", "h": 40},
    {"name": "AMP Suspension", "img": "/media/logo-raha.png", "h": 26},
    {"name": "Paar- und Familienberatung Rheintal", "img": "/media/logo-rheintal.png", "h": 18},
    {"name": "Chicken Tikka", "img": "/media/logo-paar.png", "h": 38},
]

# Branding boards: click opens the full board in the overlay.
BOARDS = [
    {"key": "oloufana", "name": "Oloufana Productions", "cover": "/media/brand-oloufana-cover.jpg",
     "board": "/media/brand-oloufana.jpg", "cat": "branding"},
    {"key": "amp", "name": "AMP Suspension", "cover": "/media/brand-amp-cover.jpg",
     "board": "/media/brand-amp.jpg", "cat": "branding"},
    {"key": "nile-motors", "name": "Nile Motors", "cover": "/media/nile-cover.webp",
     "case": "nile-motors", "cat": "branding"},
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
