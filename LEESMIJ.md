# Website Kultureel Konvent

- `site/` — de volledige website. De inhoud van deze map op de server zetten volstaat. De bestandsnamen zijn dezelfde als vroeger, dus oude links blijven werken.
- `voorbeeld.html` — de hele site in één bestand, om te bekijken of door te sturen. Niet uploaden.
- `bron/` — teksten (`inhoud.py`) en opmaak van de pagina's (`bouw.py`).

**Agenda en kalender:** komen automatisch van de DSA. Elke nacht haalt GitHub de activiteiten van alle verenigingen op en publiceert ze op GitHub Pages. Staat de site op een andere server, dan leest ze die gegevens vanzelf bij. Een activiteit klopt niet? Pas ze aan bij de DSA. Alleen wat daar niet staat, zet je in `site/evenementen.js`.

- Welke titels concert, auditie, repetitie of intern zijn, bepalen de `REGELS` in `bron/haal_dsa.py`.
- Meteen verversen: op GitHub, Actions, "Publiceer testsite", Run workflow.
- GitHub kan de nachtelijke taak stilleggen als er 60 dagen niets in de repo verandert. Zet ze dan terug aan onder Actions.

**Tekst, bestuur of repetitie-uren aanpassen:** wijzig `bron/inhoud.py`, voer `python3 bron/bouw.py` uit en upload `site/`.

**Vereniging verbergen of terug tonen:** zet `verborgen=True` in `bron/inhoud.py`, of haal het weg. Studentenfanfare Ghendt en Prometheus staan nu verborgen.

**Foto vervangen:** zet een `.webp` met dezelfde naam in `site/beeld/`.

Lettertype: Familjen Grotesk (Open Font License), lokaal meegeleverd.
