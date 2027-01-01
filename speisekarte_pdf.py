#!/usr/bin/env python3
"""Erzeugt speisekarte.pdf (A4) aus data/menu.json. Wird von build.py aufgerufen."""
import json, html, io
from pathlib import Path
import qrcode, qrcode.image.svg
from weasyprint import HTML

ROOT = Path(__file__).parent
D = json.loads((ROOT / "data/menu.json").read_text(encoding="utf-8"))
ORDER = "https://www.foodbooking.com/api/fb/0gemk"
e = lambda s: html.escape(str(s))
eur = lambda c: f"{c/100:.2f}".replace(".", ",")

def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=0)
    buf = io.BytesIO(); img.save(buf); s = buf.getvalue().decode()
    return s[s.index("<svg"):].replace('fill="#000000"', 'fill="#131311"')

def item(g):
    veg = '<span class="veg">vegetarisch</span>' if g.get("vegetarisch") else ""
    al = f'<span class="al">{" ".join(g["allergene"])}</span>' if g.get("allergene") else ""
    txt = e(g["text"]) if g.get("text") else ""
    d = f'<div class="d">{txt}{al}</div>' if (txt or al) else ""
    return (f'<div class="it"><div class="row"><span class="n">{e(g["name"])}</span>{veg}'
            f'<span class="dots"></span><span class="p">{eur(g["preis"])}</span></div>{d}</div>')

cats = "".join(
    f'<section class="cat"><h2>{e(k["name"])}</h2>{"".join(item(g) for g in k["gerichte"])}</section>'
    for k in D["kategorien"])
mini, maxi = eur(D["menues"]["Mini-Menü"]), eur(D["menues"]["Maxi-Menü"])
leg = " · ".join(f"<b>{k}</b> {v}" for k, v in D["allergen_legende"].items())
fonts = "".join(
    f'@font-face{{font-family:"{f}";font-weight:{w};src:url("fonts/{f.lower()}-latin-{w}-normal.woff2")}}'
    for f, ws in (("Inter", (400, 600, 700)), ("Montserrat", (600, 800, 900))) for w in ws)

doc = f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Speisekarte – Schlemmergrill Engelsby</title>
<style>{fonts}
@page{{size:A4;margin:14mm 14mm 18mm;
 @bottom-left{{content:"Schlemmergrill Engelsby · Beethovenstraße 2a · 24943 Flensburg · 0461 6066 · täglich 11:30–21:00";font:7.5pt Inter;color:#78736C}}
 @bottom-right{{content:"www.schlemmergrillengelsby.de · Seite " counter(page) "/" counter(pages);font:7.5pt Inter;color:#78736C}}}}
*{{box-sizing:border-box}}
body{{margin:0;font:8.6pt/1.35 Inter;color:#131311}}
header{{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:.6pt solid #E6E2DC;padding-bottom:5mm;margin-bottom:5mm}}
header img{{height:20mm}}
header .t{{text-align:right}}
header h1{{font:900 24pt/1 Montserrat;text-transform:uppercase;letter-spacing:-.02em;margin:0}}
header h1::after{{content:"";display:block;width:22mm;height:2.4pt;border-radius:1.2pt;background:#F75618;margin:2.5mm 0 0 auto}}
header p{{margin:2mm 0 0;color:#78736C;font-size:8pt}}
.cols{{columns:2;column-gap:9mm}}
.cat{{break-inside:auto;margin-bottom:4.5mm}}
h2{{font:800 9pt/1 Montserrat;letter-spacing:.14em;text-transform:uppercase;color:#F75618;margin:0 0 1.5mm;padding-bottom:1.4mm;border-bottom:.6pt solid #E6E2DC;break-after:avoid}}
.it{{break-inside:avoid;padding:1.05mm 0}}
.row{{display:flex;align-items:flex-end;gap:1.5mm}}
.n{{font:700 9pt/1.25 Montserrat}}
.dots{{flex:1;border-bottom:.9pt dotted #C9C3BA;margin-bottom:1.2mm;min-width:4mm;height:1pt}}
.p{{font:800 9.4pt/1 Montserrat;color:#F75618;font-variant-numeric:tabular-nums}}
.al{{font:400 6pt Inter;color:#A49E95;letter-spacing:.06em;margin-left:1.6mm;white-space:nowrap}}
.veg{{font:700 5.6pt Inter;text-transform:uppercase;letter-spacing:.05em;background:#3E7D4E;color:#fff;border-radius:1mm;padding:.5mm 1.1mm .3mm}}
.d{{color:#78736C;font-size:7.6pt;margin-top:.4mm;max-width:92%}}
.combo{{break-inside:avoid;background:#F7F5F2;border-top:2.4pt solid #F75618;border-radius:2.8mm;padding:3.2mm 4mm;margin:0 0 4.5mm}}
.combo h3{{font:800 9pt/1.2 Montserrat;text-transform:uppercase;margin:0 0 1.6mm}}
.combo .row{{margin-top:1.4mm}}
.combo small{{display:block;color:#78736C;font-size:7pt;margin-top:1.6mm}}
.foot{{break-inside:avoid;display:flex;gap:6mm;align-items:center;background:#131311;color:#F7F5F2;border-radius:2.8mm;padding:4mm 5mm;margin-top:2mm}}
.foot svg{{width:23mm;height:23mm;background:#fff;padding:1.6mm;border-radius:1.5mm;flex:none}}
.foot b{{font:800 11pt/1.15 Montserrat;text-transform:uppercase;display:block;margin-bottom:1mm}}
.foot p{{margin:0 0 .8mm;font-size:8pt;line-height:1.4;color:#D8D3CB}}
.foot .o{{color:#F75618;font-weight:700}}
.leg{{font-size:6.8pt;color:#78736C;margin-top:4mm;line-height:1.5}}
</style></head><body>
<header><img src="img/logo-quer.svg" alt="Schlemmergrill Engelsby"><div class="t"><h1>Speisekarte</h1><p>Preise in Euro inkl. MwSt.</p></div></header>
<div class="cols">
<div class="combo"><h3>Mach ein Menü draus</h3><div>Zu jedem Burger, jeder Wurst, jedem Teller und Snack.</div>
<div class="row"><span class="n">Mini-Menü</span><span class="dots"></span><span class="p">+ {mini}</span></div><div class="d">Kleine Pommes, Kroketten oder Texas Potatoes, ein Dip und ein Getränk (0,33 l).</div>
<div class="row"><span class="n">Maxi-Menü</span><span class="dots"></span><span class="p">+ {maxi}</span></div><div class="d">Große Pommes, Chili-Cheese-Pommes, Kroketten oder Texas Potatoes, ein Dip und ein Getränk (0,33 l).</div>
<small>Getränk inklusive, zzgl. Pfand. Dip nach Wahl: Ketchup, Schlemmer-Mayo oder Remoulade, andere Dips + 1,00. Chili-Cheese-Pommes im Mini-Menü + 1,50.</small></div>
{cats}
<div class="foot">{qr_svg(ORDER)}<div><b>Online bestellen, selbst abholen</b><p>QR-Code scannen, bestellen und ohne Wartezeit abholen. <span class="o">Vorbestellen: 0461 6066</span></p><p>Liefern lassen über Lieferando.</p></div></div>
<div class="leg"><b>Allergene:</b> {leg}. Vorläufige Angaben, Fragen gern direkt an der Theke. Getränke zzgl. Pfand, soweit nicht anders angegeben.</div>
</div></body></html>"""

HTML(string=doc, base_url=str(ROOT)).write_pdf(ROOT / "speisekarte.pdf")
print("speisekarte.pdf geschrieben")
