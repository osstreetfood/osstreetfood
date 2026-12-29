#!/usr/bin/env python3
"""
Bygger osstreetfood.se.

  python3 _bygg/bygg.py

Rätter och priser ligger i  _bygg/menyer.json
Texter, länkar, adresser och lunch ligger i RESTAURANGER här nedanför.

Skriptet skapar: index.html, utby/, landala/, tacos/, 404.html,
sitemap.xml, robots.txt och llms.txt. Ändra inte de filerna för hand –
de skrivs över nästa gång skriptet körs.
"""
import datetime
import html
import json
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
SAJT = "https://osstreetfood.se"
VERSION = "12"  # höj när css/js ändras, så att besökare får den nya versionen
IDAG = datetime.date.today()
INSTAGRAM = "https://www.instagram.com/os_streetfood/"

# ---------------------------------------------------------------- menyer

_data = json.loads((ROT / "_bygg/menyer.json").read_text(encoding="utf-8"))
MENY_LANDALA = _data["landala"]
MENY_UTBY = [_data["utby_istallet_for_landala"].get(s["id"], s) for s in MENY_LANDALA]
MENY_TACOS = _data["tacos"]

# ---------------------------------------------------------------- texter

SV = {
    "lang": "sv", "locale": "sv_SE",
    "hem": "till startsidan", "byt": "Byt restaurang",
    "menyn": "Menyn", "bestall": "Beställ", "hitta": "Hitta hit",
    "tider": "Ni hittar öppettider för respektive restaurang på Google och Instagram",
    "karta": "Öppna i Google Maps",
    "galleri": "Följ smaken", "insta": "@os_streetfood på Instagram",
    "forra": "Föregående bild", "nasta": "Nästa bild", "bild": "Bild {n} av {tot}",
    "veg": "Vegetariskt", "ort": "Göteborg", "start": "Startsida",
    "allergi": "Vid allergi – fråga gärna personalen.",
}
EN = {
    "lang": "en", "locale": "en_GB",
    "hem": "back to the start page", "byt": "Switch restaurant",
    "menyn": "The menu", "bestall": "Order", "hitta": "Find us",
    "tider": "You'll find our opening hours on Google and Instagram",
    "karta": "Open in Google Maps",
    "galleri": "Follow the flavour", "insta": "@os_streetfood on Instagram",
    "forra": "Previous photo", "nasta": "Next photo", "bild": "Photo {n} of {tot}",
    "veg": "Vegetarian", "ort": "Gothenburg", "start": "Start page",
    "allergi": None,  # ligger som notis sist i menyn
}

BILDSPEL = [
    ("slide-burgers-flatlay", "Burgare och friesbox uppifrån", "Burgers and a loaded fries box from above"),
    ("slide-smoke", "Tre smash burgers framför rök", "Three smash burgers in front of smoke"),
    ("slide-friesbox", "Friesbox med friterad kyckling och gräslök", "Fries box with fried chicken and chives"),
    ("slide-plate", "Burgare med pommes på tallrik", "Burger and fries on a plate"),
    ("slide-nachos", "Nacho plate serveras vid bordet", "Nacho plate being served at the table"),
    ("slide-mac-bowl", "Bowl toppad med fetaost och gräslök", "Bowl topped with feta cheese and chives"),
    ("slide-kitchen", "Burgare byggs i köket", "Burgers being built in the kitchen"),
]


def lunch_os(tider):
    return {
        "tider": tider,
        "pris": 129,
        "ingar": ["Burgare", "Regular Fries", "Dricka"],
        "text": "Burgare, Regular Fries och dricka ingår.",
    }


MENYTILLAGG = [("Regular Fries + dricka", 45), ("Fries Box + dricka", 70)]

RESTAURANGER = {
    "utby": {
        "t": SV, "tema": "os", "farg": "#131313",
        "namn": "O's Streetfood Utby", "kort": "Utby", "nav": "Utby", "chip": "O's Streetfood Utby",
        "omrade": "Utby", "gata": "Hagbergsgatan 14", "postnr": "415 71",
        "geo": (57.7360534, 12.0472033),
        "karta": "https://www.google.com/maps/place/O%E2%80%99s+Street+Food/@57.7360534,12.0472033,17z/data=!3m1!4b1!4m6!3m5!1s0x464ff5538a0332ff:0xec9b750895edf884!8m2!3d57.7360534!4d12.0472033!16s%2Fg%2F11kq9l9q3d?entry=ttu",
        "logga": ("os", 600, 532), "hero": "hero-utby", "hero_mått": (1320, 2378), "og": "og-utby",
        "hero_alt": "O's friterade kycklingburgare med smält cheddar",
        "rubrik": ("Great vibes", "at O's"),
        "ingress": "Smash burgers & street food på Hagbergsgatan i Utby.",
        "titel": "O's Streetfood Utby – Smash burgers & street food i Göteborg",
        "beskrivning": "Smash burgers, fries och friterad kycklingburgare på Hagbergsgatan 14 i Utby, Göteborg. Lunch 129 kr tisdag–fredag. Se menyn och beställ online.",
        "kok": ["Hamburgare", "Street food"], "prisklass": "99–149 kr",
        "marquee": ["Burgers", "Streetfood", "Fries & Sides"],
        "meny": MENY_UTBY, "lunch": lunch_os("Tisdag–fredag 11:30–14:00"), "tillagg": MENYTILLAGG,
        "bestall": ("Beställ nu", "Beställ här – Utby", "https://os-streetfood.yabie.online/"),
        "leverans": ("Foodora", "https://www.foodora.se/restaurant/obt8/os-street-food"),
    },
    "landala": {
        "t": SV, "tema": "os", "farg": "#131313",
        "namn": "O's Streetfood Landala", "kort": "Landala", "nav": "Landala", "chip": "O's Streetfood Landala",
        "omrade": "Landala", "gata": "Kapellplatsen 3", "postnr": "411 31",
        "geo": (57.6933391, 11.9707181),
        "karta": "https://maps.app.goo.gl/M5MbHSyYvG5X7ZVm7",
        "logga": ("os", 600, 532), "hero": "hero-landala", "hero_mått": (1600, 2867), "og": "og-landala",
        "hero_alt": "Smash burger i papper från O's Streetfood",
        "rubrik": ("Great vibes", "at O's"),
        "ingress": "Smash burgers & street food på Kapellplatsen i Landala.",
        "titel": "O's Streetfood Landala – Smash burgers & street food i Göteborg",
        "beskrivning": "Burgare och street food på Kapellplatsen 3 i Landala, Göteborg. Smash burgers, steak sandwich och wings. Lunch 129 kr måndag–fredag. Beställ online.",
        "kok": ["Hamburgare", "Street food"], "prisklass": "99–189 kr",
        "marquee": ["Burgers", "Streetfood", "Fries & Sides"],
        "meny": MENY_LANDALA, "lunch": lunch_os("Måndag–fredag 11:00–14:00"), "tillagg": MENYTILLAGG,
        "bestall": ("Beställ nu", "Beställ här – Landala", "https://osstreetfoodlandala.yabie.online"),
        "leverans": ("Foodora", "https://www.foodora.se/restaurant/ud2h/os-street-food-landala"),
    },
    "tacos": {
        "t": EN, "tema": "tacos", "farg": "#faf1e2",
        "namn": "TacO's Lindholmen", "kort": "TacO's", "nav": "Lindholmen", "chip": "TacO's",
        "omrade": "Lindholmen", "gata": "Lindholmsallén 8A", "postnr": "417 55",
        "geo": (57.7119607, 11.9456118),
        "karta": "https://maps.app.goo.gl/T4KLPFg5Uqsrh1fZ9",
        "logga": ("tacos", 404, 404), "hero": "hero-tacos", "hero_mått": (1600, 2133), "og": "og-tacos",
        "hero_alt": "Birria tacos with consommé and lime from TacO's",
        "rubrik": ("Great vibes", "at TacO's"),
        "ingress": "Birria tacos, burritos & bowls in Lindholmen.",
        "titel": "TacO's Lindholmen – Birria tacos & burritos in Gothenburg",
        "beskrivning": "Birria tacos with consommé, burritos and bowls at Lindholmsallén 8A in Lindholmen, Gothenburg. Lunch 139 kr Monday–Friday. Order online or on Wolt.",
        "kok": ["Mexican", "Tacos"], "prisklass": "129–179 kr",
        "marquee": ["Birria Tacos", "Burritos", "Bowls"],
        "meny": MENY_TACOS,
        "lunch": {
            "tider": "Monday–Friday 11:00–14:00", "pris": 139,
            "text": "Choose between tacos, burritos & bowls. Drink and coffee included.",
        },
        "tillagg": None,
        "bestall": ("Order now", "Order now", "https://yabie.online/tacos/sv"),
        "leverans": ("Wolt", "https://wolt.com/sv/swe/goteborg/venue/tacos-14148"),
    },
}

START = {
    "titel": "O's Streetfood – Smash burgers, street food & birria tacos i Göteborg",
    "beskrivning": "Smash burgers, street food, birria tacos och burritos i Göteborg. Välj din restaurang – O's Streetfood i Utby eller Landala, eller TacO's på Lindholmen.",
}

# ---------------------------------------------------------------- hjälpare


def esc(s):
    return html.escape(str(s), quote=False)


def attr(s):
    return html.escape(str(s), quote=True).replace("&#x27;", "'")


def brand(s):
    """Skyddar gement s i O's / TacO's där CSS annars gör allt versalt."""
    return re.sub(r"(TacO's|O's)", r'<span class="nocaps">\1</span>', esc(s))


def priser(p):
    return [int(x) for x in re.findall(r"\d+", p)]


def adress(r):
    return f"{r['gata']}, {r['postnr']} Göteborg"


def bild(bas, namn, alt, klass, matt, hero=False, sizes="100vw"):
    w, h = matt
    ladda = 'fetchpriority="high"' if hero else 'loading="lazy" decoding="async"'
    return (
        f'<img class="{klass}" src="{bas}assets/img/{namn}-800.jpg" '
        f'srcset="{bas}assets/img/{namn}-800.jpg 800w, {bas}assets/img/{namn}-1600.jpg {w}w" '
        f'sizes="{sizes}" width="{w}" height="{h}" alt="{attr(alt)}" {ladda}>'
    )


def jpgmatt(namn):
    """Läser bredd och höjd ur en jpg-fil."""
    b = (ROT / f"assets/img/{namn}-1600.jpg").read_bytes()
    i = 2
    while i < len(b):
        m, n = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + n
    raise ValueError(namn)


# ---------------------------------------------------------------- strukturerad data

ORG_ID = f"{SAJT}/#organization"


def ld_restaurang(key, full=True):
    r = RESTAURANGER[key]
    url = f"{SAJT}/{key}/"
    d = {
        "@type": "Restaurant",
        "@id": f"{url}#restaurant",
        "name": r["namn"],
        "url": url,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": r["gata"],
            "postalCode": r["postnr"],
            "addressLocality": "Göteborg",
            "addressCountry": "SE",
        },
        "servesCuisine": r["kok"],
        "image": f"{SAJT}/assets/img/{r['og']}.jpg",
    }
    if not full:
        return d
    if key == "tacos":
        d["alternateName"] = "TacO's"
    d.update({
        "description": r["beskrivning"],
        "logo": f"{SAJT}/assets/logos/{r['logga'][0]}.webp",
        "geo": {"@type": "GeoCoordinates", "latitude": r["geo"][0], "longitude": r["geo"][1]},
        "hasMap": r["karta"],
        "priceRange": r["prisklass"],
        "currenciesAccepted": "SEK",
        "parentOrganization": {"@id": ORG_ID},
        "sameAs": [INSTAGRAM, r["leverans"][1]],
        "potentialAction": [
            {"@type": "OrderAction", "target": r["bestall"][2]},
            {"@type": "OrderAction", "target": r["leverans"][1]},
        ],
        "hasMenu": ld_meny(key),
    })
    return d


def ld_meny(key):
    r = RESTAURANGER[key]
    sv = r["t"] is SV
    lunch = r["lunch"]

    def erbjudande(p, namn=None):
        o = {"@type": "Offer", "price": p, "priceCurrency": "SEK"}
        return {**o, "name": namn} if namn else o

    sektioner = [{
        "@type": "MenuSection",
        "name": "Lunch",
        "description": f"{lunch['tider']}. {lunch['text']}",
        "hasMenuItem": [{"@type": "MenuItem", "name": "Lunch", "description": lunch["text"],
                         "offers": erbjudande(lunch["pris"])}],
    }]
    for s in r["meny"]:
        sek = {"@type": "MenuSection", "name": s["title"]}
        beskr = [s["intro"]] if s.get("intro") else []
        beskr += [n["text"] for n in s.get("notes", [])]
        if s["id"] == "burgers" and r["tillagg"]:
            beskr.append("Utanför lunchen kan burgaren göras till meny: burgarens pris plus "
                         + " eller plus ".join(f"{p} kr för {n}" for n, p in r["tillagg"]) + ".")
        if beskr:
            sek["description"] = " ".join(b if b[-1] in ".!?" else b + "." for b in beskr)
        sek["hasMenuItem"] = []
        for i in s["items"]:
            p = priser(i["price"])
            rad = {"@type": "MenuItem", "name": i["name"]}
            text = ". ".join(x.rstrip(".") for x in (i.get("desc"), i.get("note")) if x)
            if text:
                rad["description"] = text
            rad["offers"] = (erbjudande(p[0]) if len(p) == 1
                             else [erbjudande(p[0], "2 tacos"), erbjudande(p[1], "3 tacos")])
            sek["hasMenuItem"].append(rad)
        sektioner.append(sek)
    return {
        "@type": "Menu",
        "name": f"{'Meny' if sv else 'Menu'} – {r['namn']}",
        "url": f"{SAJT}/{key}/#menu",
        "inLanguage": r["t"]["lang"],
        "hasMenuSection": sektioner,
    }


def ld_org():
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": "O's Streetfood",
        "url": f"{SAJT}/",
        "logo": f"{SAJT}/assets/logos/os.webp",
        "sameAs": [INSTAGRAM],
    }


def ld_script(graf):
    j = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, separators=(",", ":"))
    assert "</" not in j
    return f'<script type="application/ld+json">{j}</script>'


# ---------------------------------------------------------------- sidhuvud


def head(bas, titel, beskr, stig, og, og_alt, t, farg, graf, extra=""):
    url = f"{SAJT}{stig}"
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">{extra}
  <title>{esc(titel)}</title>
  <meta name="description" content="{attr(beskr)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="{farg}">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="O's Streetfood">
  <meta property="og:locale" content="{t['locale']}">
  <meta property="og:title" content="{attr(titel)}">
  <meta property="og:description" content="{attr(beskr)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SAJT}/assets/img/{og}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{attr(og_alt)}">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="{bas}favicon.ico" sizes="16x16 32x32 48x48">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{bas}css/styles.css?v={VERSION}">
  {ld_script(graf)}
</head>
"""


# ---------------------------------------------------------------- restaurangsida


def sida(key):
    r, t = RESTAURANGER[key], RESTAURANGER[key]["t"]
    bas = "../"
    url = f"{SAJT}/{key}/"
    rund = r["tema"] == "tacos"
    lnamn, lw, lh = r["logga"]
    blank = 'target="_blank" rel="noopener"'

    graf = [
        ld_restaurang(key),
        ld_org(),
        {"@type": "WebPage", "@id": url, "url": url, "name": r["titel"], "description": r["beskrivning"],
         "inLanguage": t["lang"], "about": {"@id": f"{url}#restaurant"},
         "isPartOf": {"@id": f"{SAJT}/#website"},
         "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "O's Streetfood", "item": f"{SAJT}/"},
             {"@type": "ListItem", "position": 2, "name": r["namn"], "item": url}]}},
    ]

    aktiv = ' aria-current="page"'
    valjare = "".join(
        f'\n      <a class="switch-btn{" is-active" if k == key else ""}" href="{bas}{k}/"'
        f'{aktiv if k == key else ""}>{brand(o["kort"])}</a>'
        for k, o in RESTAURANGER.items())

    enhet = "".join(f'<span>{brand(x)}</span><span class="dot">✦</span>' for x in r["marquee"]) * 4
    rad1, rad2 = r["rubrik"]
    knapp, knapp_stor, order_url = r["bestall"]
    lev, lev_url = r["leverans"]

    ut = head(bas, r["titel"], r["beskrivning"], f"/{key}/", r["og"], r["hero_alt"], t, r["farg"], graf)
    ut += f"""<body data-theme="{r['tema']}">

  <header class="topnav">
    <a class="nav-brand" href="{bas}" aria-label="{attr(r['namn'])} – {t['hem']}">
      <img class="nav-logo{' nav-logo--round' if rund else ''}" src="{bas}assets/logos/{lnamn}.webp" width="{lw}" height="{lh}" alt="">
      <span class="nav-name">{brand(r['nav'])}</span>
    </a>
    <nav class="switcher" aria-label="{t['byt']}">{valjare}
    </nav>
  </header>

  <main>
    <section class="hero">
      {bild(bas, r['hero'], r['hero_alt'], 'hero-img', r['hero_mått'], hero=True)}
      <div class="hero-veil"></div>
      <div class="hero-content">
        <h1 class="hero-heading">
          <span class="hero-kicker">{brand(r['namn'])}</span>
          <span class="hero-title"><span>{brand(rad1)}</span> <span class="accent">{brand(rad2)}</span></span>
        </h1>
        <p class="hero-lead">{esc(r['ingress'])}</p>
        <div class="hero-ctas">
          <a class="btn btn-primary" href="{order_url}" {blank}>{knapp}</a>
          <a class="btn btn-outline btn-onphoto" href="{lev_url}" {blank}>{lev}</a>
        </div>
      </div>
    </section>

    <div class="marquee" aria-hidden="true">
      <div class="marquee-track"><div class="marquee-seq">{enhet}</div><div class="marquee-seq">{enhet}</div></div>
    </div>

    <section class="menu" id="menu">
      <div class="menu-head" data-reveal>
        <h2 class="h2">{t['menyn']}</h2>
        <span class="chip">{brand(r['chip'])}</span>
      </div>
{lunch_html(r)}
{"".join(sektion_html(s, t, bas) for s in r['meny'])}"""
    if t["allergi"]:
        ut += f"""
      <p class="allergy-note" data-reveal>{t['allergi']}</p>"""
    ut += f"""
    </section>

    <section class="order" id="order" data-reveal>
      <h2 class="h2">{t['bestall']}</h2>
      <div class="order-btns">
        <a class="btn btn-primary btn-big" href="{order_url}" {blank}>{knapp_stor}</a>
        <a class="btn btn-outline btn-big" href="{lev_url}" {blank}>{lev}</a>
      </div>
    </section>

    <section class="find" id="find" data-reveal>
      <h2 class="h2">{t['hitta']}</h2>
      <address class="find-address">
        <span class="find-street">{r['gata']}</span>
        <span class="find-city">{r['postnr']} Göteborg</span>
      </address>
      <p class="find-hours">{t['tider']}</p>
      <a class="btn btn-outline btn-big" href="{attr(r['karta'])}" {blank}>{t['karta']}</a>
    </section>
{galleri_html(t, bas)}
  </main>

  <footer class="footer">
    <img class="footer-logo{' footer-logo--round' if rund else ''}" src="{bas}assets/logos/{lnamn}.webp" width="{lw}" height="{lh}" alt="{attr("TacO's" if rund else "O's Streetfood")} {'logo' if t is EN else 'logotyp'}" loading="lazy">
    <p class="footer-name">{brand(r['namn'])} · {t['ort']}</p>
    <nav class="footer-links" aria-label="{'Footer' if t is EN else 'Sidfot'}">
      <a href="{INSTAGRAM}" {blank}>Instagram</a>
      <a href="{attr(r['karta'])}" {blank}>{t['hitta']}</a>
      <a href="{bas}">{t['byt']}</a>
    </nav>
    <p class="footer-fine">© <span data-year>{IDAG.year}</span> O's Streetfood. Great vibes only.</p>
  </footer>

  <script src="{bas}js/app.js?v={VERSION}" defer></script>
</body>
</html>
"""
    return ut


def lunch_html(r):
    l = r["lunch"]
    if not r["tillagg"]:
        return f"""
      <div class="deals" data-reveal>
        <div class="deal deal--lunch">
          <p class="deal-when">{l['tider']}</p>
          <h3 class="deal-title">Lunch {l['pris']} kr</h3>
          <p class="deal-text">{esc(l['text'])}</p>
        </div>
      </div>
"""
    ingar = "".join(f"<li>{esc(x)}</li>" for x in l["ingar"])
    till = "".join(
        f'\n            <li><span class="deal-add">{esc(n)}</span> <span class="leader" aria-hidden="true"></span> <span class="price">+ {p} kr</span></li>'
        for n, p in r["tillagg"])
    return f"""
      <div class="deals deals--two" data-reveal>
        <div class="deal deal--lunch">
          <p class="deal-when">{l['tider']}</p>
          <h3 class="deal-title">Lunch {l['pris']} kr</h3>
          <p class="deal-text">Detta ingår:</p>
          <ul class="deal-incl">{ingar}</ul>
        </div>
        <div class="deal deal--meal">
          <p class="deal-when">Utanför lunchen</p>
          <h3 class="deal-title">Gör burgaren till meny</h3>
          <ul class="deal-adds">{till}
          </ul>
        </div>
      </div>
"""


def rad_html(i):
    meta = f' <span class="item-meta">{esc(i["meta"])}</span>' if i.get("meta") else ""
    ut = f"""
          <div class="menu-item">
            <div class="item-row">
              <h4 class="item-name">{brand(i['name'])}{meta}</h4>
              <span class="leader" aria-hidden="true"></span>
              <span class="price">{esc(i['price'])}</span>
            </div>"""
    if i.get("desc"):
        ut += f'\n            <p class="item-desc">{esc(i["desc"])}</p>'
    if i.get("note"):
        ut += f'\n            <p class="item-note">{esc(i["note"])}</p>'
    return ut + "\n          </div>"


def sektion_html(s, t, bas):
    tagg = f' <em class="section-tag">{esc(s["tag"])}</em>' if s.get("tag") else ""
    intro = f'\n        <p class="section-intro">{esc(s["intro"])}</p>' if s.get("intro") else ""
    noter = "".join(
        f'\n        <p class="section-note{" section-note--em" if n.get("em") else ""}">{esc(n["text"])}'
        + (f' <img class="veggie-icon" src="{bas}assets/veggie.webp" width="24" height="24" alt="{t["veg"]}" loading="lazy">' if n.get("veggie") else "")
        + "</p>" for n in s.get("notes", []))
    kompakt = s.get("compact")
    return f"""
      <section class="menu-section" id="section-{s['id']}" data-reveal>
        <h3 class="section-title"><span>{brand(s['title'])}</span>{tagg}</h3>{intro}
        <div class="menu-items{' menu-items--grid' if kompakt else ''}">{"".join(rad_html(i) for i in s['items'])}
        </div>{noter}
      </section>
"""


def galleri_html(t, bas):
    tot = len(BILDSPEL)
    bilder = "".join(
        f'\n        <div class="slide{" is-active" if n == 0 else ""}">'
        + bild(bas, namn, en if t is EN else sv, "slide-img", jpgmatt(namn), sizes="(min-width: 1080px) 1010px, 100vw")
        + "</div>" for n, (namn, sv, en) in enumerate(BILDSPEL))
    prickar = "".join(
        f'<button type="button" class="slide-dot{" is-active" if n == 0 else ""}" data-slide="{n}" aria-label="{t["bild"].format(n=n + 1, tot=tot)}"></button>'
        for n in range(tot))
    return f"""
    <section class="gallery" data-reveal>
      <h2 class="h2">{t['galleri']}</h2>
      <div class="slideshow" data-slideshow>{bilder}
        <button type="button" class="slide-edge slide-edge--prev" data-dir="-1" aria-label="{t['forra']}"></button>
        <button type="button" class="slide-edge slide-edge--next" data-dir="1" aria-label="{t['nasta']}"></button>
        <div class="slide-dots">{prickar}</div>
      </div>
      <a class="btn btn-outline btn-big" href="{INSTAGRAM}" target="_blank" rel="noopener">{t['insta']}</a>
    </section>"""


# ---------------------------------------------------------------- startsida


def kort_html(bas):
    kort = [
        ("utby", "Friterad kycklingburgare hos O's Streetfood Utby", "Utby", "Smash burgers & street food"),
        ("landala", "Smash burger hos O's Streetfood Landala", "Landala", "Smash burgers & street food"),
        ("tacos", "Birria tacos hos TacO's Lindholmen", "Lindholmen", "Birria tacos & burritos"),
    ]
    ut = ""
    for n, (key, alt, namn, text) in enumerate(kort):
        r = RESTAURANGER[key]
        lnamn, lw, lh = r["logga"]
        rund = " card-logo--round" if key == "tacos" else ""
        w, h = r["hero_mått"]
        ut += f"""
        <a class="landing-card" href="{bas}{key}/" style="--i:{n}">
          <img class="card-photo" src="{bas}assets/img/{r['hero']}-800.jpg" width="800" height="{round(800 * h / w)}" alt="{attr(alt)}">
          <span class="card-veil"></span>
          <span class="card-text">
            <img class="card-logo{rund}" src="{bas}assets/logos/{lnamn}.webp" width="{lw}" height="{lh}" alt="{attr("TacO's" if key == "tacos" else "O's Streetfood")}">
            <span class="card-name">{namn}</span>
            <span class="card-desc">{esc(text)}</span>
            <span class="card-address">{r['gata']}</span>
          </span>
        </a>"""
    return ut


def startsida():
    graf = [
        {"@type": "WebSite", "@id": f"{SAJT}/#website", "url": f"{SAJT}/", "name": "O's Streetfood",
         "inLanguage": "sv", "publisher": {"@id": ORG_ID}},
        {**ld_org(), "description": START["beskrivning"],
         "subOrganization": [{"@id": f"{SAJT}/{k}/#restaurant"} for k in RESTAURANGER]},
        *[ld_restaurang(k, full=False) for k in RESTAURANGER],
    ]
    # Gamla länkar (osstreetfood.se/#utby osv.) skickas vidare direkt.
    gamla = """
  <script>
    (function () {
      function vidare() {
        var k = location.hash.slice(1).toLowerCase();
        if (/^(utby|landala|tacos)$/.test(k)) location.replace(k + "/");
      }
      vidare();
      addEventListener("hashchange", vidare);
    })();
  </script>"""
    return head("", START["titel"], START["beskrivning"], "/", "og-image",
                "Smash burgers och friesbox från O's Streetfood", SV, "#131313", graf, gamla) + f"""<body data-theme="os">

  <main class="landing">
    <div class="landing-inner">
      <img class="landing-logo" src="assets/logos/os.webp" alt="O's Streetfood" width="600" height="532">
      <h1 class="landing-title">Välj din <span class="accent">restaurang</span></h1>
      <p class="landing-sub">Tre kök i Göteborg. Samma kärlek till street food.</p>
      <div class="landing-cards">{kort_html("")}
      </div>
    </div>
  </main>

</body>
</html>
"""


def sida404():
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sidan finns inte – O's Streetfood</title>
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#131313">
  <link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/styles.css?v={VERSION}">
</head>
<body data-theme="os">

  <main class="landing">
    <div class="landing-inner">
      <a href="/"><img class="landing-logo" src="/assets/logos/os.webp" alt="O's Streetfood – till startsidan" width="600" height="532"></a>
      <h1 class="landing-title">Sidan <span class="accent">finns inte</span></h1>
      <p class="landing-sub">Men maten gör det. Välj din restaurang här nedanför.</p>
      <div class="landing-cards">{kort_html("/")}
      </div>
    </div>
  </main>

</body>
</html>
"""


# ---------------------------------------------------------------- sökmotorer och AI


def llms():
    ut = [
        "# O's Streetfood",
        "",
        "> Tre restauranger i Göteborg: O's Streetfood Utby och O's Streetfood Landala (smash burgers och street food) "
        "samt TacO's Lindholmen (birria tacos, burritos och bowls). Den här filen innehåller adresser, lunch, "
        "beställningslänkar och hela menyerna med priser i svenska kronor (SEK).",
        "",
        f"Uppdaterad: {IDAG.isoformat()}. Webbplats: {SAJT}/. Instagram: {INSTAGRAM}",
    ]
    for key, r in RESTAURANGER.items():
        sv = r["t"] is SV
        l = r["lunch"]
        ut += ["", f"## {r['namn']}", "",
               f"- {'Sida' if sv else 'Page'}: {SAJT}/{key}/",
               f"- {'Adress' if sv else 'Address'}: {adress(r)}",
               f"- {'Karta' if sv else 'Map'}: {r['karta']}",
               f"- {'Beställ online' if sv else 'Order online'}: {r['bestall'][2]}",
               f"- {r['leverans'][0]}: {r['leverans'][1]}",
               f"- Lunch: {l['tider']}, {l['pris']} kr. {l['text']}"]
        if r["tillagg"]:
            ut.append("- Meny utanför lunchen: burgarens pris plus "
                      + " eller plus ".join(f"{p} kr för {n}" for n, p in r["tillagg"]) + ".")
        for s in r["meny"]:
            ut += ["", f"### {s['title']}" + (f" ({s['tag']})" if s.get("tag") else ""), ""]
            if s.get("intro"):
                ut += [s["intro"], ""]
            for i in s["items"]:
                pris = i["price"].replace(":-", " kr")
                extra = ". ".join(x.rstrip(".") for x in (i.get("desc"), i.get("note")) if x)
                meta = f" ({i['meta']})" if i.get("meta") else ""
                ut.append(f"- {i['name']}{meta}: {pris}" + (f" – {extra}" if extra else ""))
            if s.get("notes"):
                ut += [""] + [n["text"].replace(":-", " kr") for n in s["notes"]]
    return "\n".join(ut) + "\n"


def sitemap():
    rader = "".join(
        f"\n  <url><loc>{SAJT}{s}</loc><lastmod>{IDAG.isoformat()}</lastmod></url>"
        for s in ["/"] + [f"/{k}/" for k in RESTAURANGER])
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{rader}\n</urlset>\n')


ROBOTS = f"""# Alla sökmotorer och AI-tjänster är välkomna.
User-agent: *
Allow: /

Sitemap: {SAJT}/sitemap.xml
"""


def skriv(stig, text):
    f = ROT / stig
    f.parent.mkdir(exist_ok=True)
    f.write_text(text, encoding="utf-8")
    print(f"  {stig}  ({len(text.encode()) / 1024:.0f} kB)")


if __name__ == "__main__":
    skriv("index.html", startsida())
    for k in RESTAURANGER:
        skriv(f"{k}/index.html", sida(k))
    skriv("404.html", sida404())
    skriv("llms.txt", llms())
    skriv("sitemap.xml", sitemap())
    skriv("robots.txt", ROBOTS)
