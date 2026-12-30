# Website Schlemmergrill Engelsby

Statische Website für www.schlemmergrillengelsby.de, ausgeliefert über GitHub Pages.

- `index.html` – Startseite mit Speisekarte, Allergenen, Öffnungszeiten
- `impressum.html`, `datenschutz.html` – Rechtstexte
- `img/` – Logos und Produktfotos, `fonts/` – Montserrat und Inter (selbst gehostet, SIL OFL)

## Preise und Gerichte ändern
Die Karte steht in `index.html` im Script-Block `const M={...}` (Preise in Cent).
Allergene stehen direkt darüber in `const AL={...}`.

## Domain umstellen (noch nicht erledigt)
1. Datei `CNAME` mit dem Inhalt `www.schlemmergrillengelsby.de` anlegen.
2. Bei Strato für die Hauptdomain die A-Records auf
   185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 setzen
   und für `www` einen CNAME auf `julianptrsn.github.io.`.
   MX-Einträge (E-Mail) nicht ändern.
3. In GitHub unter Settings → Pages „Enforce HTTPS“ einschalten, sobald möglich.
