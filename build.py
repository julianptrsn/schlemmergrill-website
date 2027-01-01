#!/usr/bin/env python3
"""Schreibt Speisekarte, Klassiker, Galerie und Menü-Daten für Google aus data/menu.json
fest in index.html. Nach jeder Änderung an data/menu.json ausführen: python3 build.py"""
import json, re, html
from pathlib import Path

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "data/menu.json").read_text(encoding="utf-8"))
SITE = "https://www.schlemmergrillengelsby.de"
e = lambda s: html.escape(str(s), quote=True)
eur = lambda c: f"{c/100:.2f}".replace(".", ",")
LEG = DATA["allergen_legende"]


def item(g):
    th = (f'<img class="th" src="img/th/{e(g["foto"])}.webp" alt="" width="56" height="56" loading="lazy">'
          if g["foto"] else "")
    veg = '<span class="tag">vegetarisch</span>' if g["vegetarisch"] else ""
    txt = f'<span class="d">{e(g["text"])}</span>' if g["text"] else ""
    al = ""
    if g["allergene"]:
        names = ", ".join(LEG[c] for c in g["allergene"])
        al = f'<span class="al" title="{e(names)}">Allergene: {" ".join(g["allergene"])}</span>'
    return (f'<div class="item">{th}<div><span class="n">{e(g["name"])}</span>{veg}{txt}{al}</div>'
            f'<span class="dots"></span><span class="price">{eur(g["preis"])}</span></div>')


def block_tabs():
    return "".join(
        f'<button class="tab" role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i == 0 else "false"}" '
        f'tabindex="{0 if i == 0 else -1}" data-menue="{1 if k["menue"] else 0}">{e(k["name"])}</button>'
        for i, k in enumerate(DATA["kategorien"]))


def block_board():
    out = []
    for i, k in enumerate(DATA["kategorien"]):
        hidden = "" if i == 0 else " hidden"
        out.append(f'<div class="board" role="tabpanel" id="p{i}" aria-labelledby="t{i}"{hidden}>'
                   f'<h3 class="cat-h">{e(k["name"])}</h3>' + "".join(item(g) for g in k["gerichte"]) + "</div>")
    return "\n".join(out)


def block_trio():
    return "".join(
        f'<article class="card"><img src="img/f/{e(t["foto"])}.webp" alt="{e(t["name"])}" loading="lazy" width="1000" height="750">'
        f'<div class="in"><div class="row"><h3>{e(t["name"])}</h3><span class="price">{eur(t["preis"])}</span></div>'
        f'<p>{e(t["text"])}</p></div></article>' for t in DATA["klassiker"])


def block_gal():
    return "".join(
        f'<figure><img src="img/f/{e(g["foto"])}.webp" alt="{e(g["name"])}" loading="lazy" width="1000" height="750">'
        f'<figcaption><span>{e(g["name"])}</span><span class="price">{eur(g["preis"])}</span></figcaption></figure>'
        for g in DATA["galerie"])


def block_legend():
    return " · ".join(f"{k} {v}" for k, v in LEG.items())


def block_menu_ld():
    sections = []
    for k in DATA["kategorien"]:
        items = []
        for g in k["gerichte"]:
            it = {"@type": "MenuItem", "name": g["name"],
                  "offers": {"@type": "Offer", "price": f'{g["preis"]/100:.2f}', "priceCurrency": "EUR"}}
            if g["text"]:
                it["description"] = g["text"]
            if g["foto"]:
                it["image"] = f'{SITE}/img/f/{g["foto"]}.webp'
            if g["vegetarisch"]:
                it["suitableForDiet"] = "https://schema.org/VegetarianDiet"
            items.append(it)
        sections.append({"@type": "MenuSection", "name": k["name"], "hasMenuItem": items})
    ld = {"@context": "https://schema.org", "@type": "Menu", "@id": f"{SITE}/#speisekarte",
          "name": "Speisekarte Schlemmergrill Engelsby", "inLanguage": "de", "hasMenuSection": sections}
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>"


BLOCKS = {"tabs": block_tabs, "board": block_board, "trio": block_trio, "gal": block_gal,
          "legend": block_legend, "menu-ld": block_menu_ld}

page = (ROOT / "index.html").read_text(encoding="utf-8")
for name, fn in BLOCKS.items():
    pat = re.compile(r"(<!--BUILD:%s-->).*?(<!--/BUILD:%s-->)" % (re.escape(name), re.escape(name)), re.S)
    if not pat.search(page):
        raise SystemExit(f"Markierung BUILD:{name} fehlt in index.html")
    page = pat.sub(lambda m: m.group(1) + fn() + m.group(2), page)
(ROOT / "index.html").write_text(page, encoding="utf-8")

# llms.txt mit kompakter Karte für KI-Suchdienste
lines = []
for k in DATA["kategorien"]:
    lines.append(f"\n### {k['name']}")
    lines += [f"- {g['name']}: {eur(g['preis'])} €" + (" (vegetarisch)" if g["vegetarisch"] else "") for g in k["gerichte"]]
tpl = (ROOT / "llms.tpl.txt").read_text(encoding="utf-8")
(ROOT / "llms.txt").write_text(tpl.replace("{{KARTE}}", "\n".join(lines).strip()), encoding="utf-8")
print("index.html und llms.txt aktualisiert:", sum(len(k["gerichte"]) for k in DATA["kategorien"]), "Gerichte")

# Speisekarte als PDF (speisekarte.pdf)
import subprocess, sys
subprocess.run([sys.executable, str(ROOT / "speisekarte_pdf.py")], check=True)
