# Website Schlemmergrill Engelsby

Statische Website für www.schlemmergrillengelsby.de, ausgeliefert über GitHub Pages.

- `index.html` – Startseite mit Speisekarte, Allergenen, Öffnungszeiten
- `impressum.html`, `datenschutz.html` – Rechtstexte
- `img/` – Logos und Produktfotos, `fonts/` – Montserrat und Inter (selbst gehostet, SIL OFL)

## Preise und Gerichte ändern
Alle Gerichte, Preise (in Cent), Fotos und Allergene stehen in `data/menu.json`.
Danach `python3 build.py` ausführen: Das schreibt Speisekarte, Klassiker, Galerie und die
Menü-Daten für Google fest in `index.html` und aktualisiert `llms.txt` (für KI-Suchdienste).
Text um die Karte herum für `llms.txt` steht in `llms.tpl.txt`.

## Öffnungszeiten
In `index.html`: `STD` (normale Zeiten), `SPECIAL` (Sonderzeiten je Datum), `NOTICE` (Hinweisbalken).

## Domain umstellen (noch nicht erledigt)
1. Datei `CNAME` mit dem Inhalt `www.schlemmergrillengelsby.de` anlegen.
2. Bei Strato für die Hauptdomain die A-Records auf
   185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 setzen
   und für `www` einen CNAME auf `julianptrsn.github.io.`.
   MX-Einträge (E-Mail) nicht ändern.
3. In GitHub unter Settings → Pages „Enforce HTTPS“ einschalten, sobald möglich.

## Speisekarte als PDF
`python3 build.py` erzeugt zusätzlich `speisekarte.pdf` (A4, zwei Seiten) über `speisekarte_pdf.py` aus `data/menu.json`. Benötigt: `pip install weasyprint qrcode`. Der QR-Code führt zur Online-Bestellung (GloriaFood). Logo: `img/logo-quer.svg`.
