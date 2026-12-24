# Website Kultureel Konvent

- `site/` — de volledige website. De inhoud van deze map op de server zetten volstaat. De bestandsnamen zijn dezelfde als vroeger, dus oude links blijven werken.
- `voorbeeld.html` — de hele site in één bestand, om te bekijken of door te sturen. Niet uploaden.
- `bron/` — teksten (`inhoud.py`) en opmaak van de pagina's (`bouw.py`).

**Evenement toevoegen:** pas `site/evenementen.js` aan en upload dat ene bestand. Voorbije evenementen verschuiven vanzelf.

**Tekst, bestuur of repetitie-uren aanpassen:** wijzig `bron/inhoud.py`, voer `python3 bron/bouw.py` uit en upload `site/`.

**Vereniging verbergen of terug tonen:** zet `verborgen=True` in `bron/inhoud.py`, of haal het weg. Studentenfanfare Ghendt en Prometheus staan nu verborgen.

**Foto vervangen:** zet een `.webp` met dezelfde naam in `site/beeld/`.

Lettertype: Familjen Grotesk (Open Font License), lokaal meegeleverd.
