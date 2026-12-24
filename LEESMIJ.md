# Website Kultureel Konvent

**Iets aanpassen?** Ga naar [app.pagescms.org](https://app.pagescms.org), open KK-site, wijzig en klik op Save. Na enkele minuten staat het online.
**Nieuw bestuur?** Lees [OVERDRACHT.md](OVERDRACHT.md).

## Wat vind je waar in het beheerscherm

- **Verenigingen**: teksten, foto's, links en kleur per vereniging. Met "Verbergen" haal je er een van de site zonder iets te verliezen.
- **Extra evenementen**: alleen wat niet in de DSA-kalender staat. De rest komt elke nacht vanzelf van de DSA. Klopt daar iets niet, pas het dan aan bij de DSA.
- **Bestuur**, **Oud-besturen**, **Wekelijkse repetities**, **Homepage**, **De Therminal**, **Contact en instellingen**.
- **Foto's**: jpg, png of webp tot 15 MB. De site verkleint ze zelf.

Deze repo is openbaar: zet er geen documenten of foto's in die niet iedereen mag zien, ook niet tijdelijk. Oude versies blijven in de geschiedenis staan.

## Extra's

- **Story-maker voor P.R.**: `/story.html` achter het adres van de site. Kies een activiteit of een overzicht en download een story of post voor Instagram. De pagina staat niet in het menu.
- **Kom eens proberen**: dit blok op de homepage verschijnt vanzelf zodra er binnen twee maanden audities, proeflessen of open repetities in de kalender staan.
- **Zet het in je agenda**: bezoekers abonneren zich op de Agenda-pagina of bij een vereniging. Verandert het adres van de site, dan moeten zij zich opnieuw abonneren. Maak er dus pas reclame voor als het adres vaststaat.
- **Vooruitkijken**: zet `?vandaag=2027-09-20` achter het adres om de homepage, agenda of story-maker te zien zoals op die dag.

## Engelse versie

Elke pagina bestaat ook in het Engels, onder `/en/`. In het beheerscherm staat bij Verenigingen, Homepage, Bestuur en De Therminal onderaan een blok "Engelse versie". Pas je een Nederlandse tekst aan, pas dan ook dat blok aan. Vaste woorden zoals menu en knoppen staan in `bron/bouw.py` en `bron/vast/site.js`, telkens als `T("Nederlands","English")`.

## Een ander webadres instellen

1. **GitHub**: Settings, Pages, Custom domain. Vul het adres in en klik op Save. Doe dit eerst. Vanaf dan stuurt het oude github.io-adres door, dus zorg dat stap 2 meteen kan volgen.
2. **Domeinbeheerder**: laat het adres naar GitHub verwijzen. Voor een subdomein zoals `kultureelkonvent.ugent.be` is dat een CNAME naar `<eigenaar van de repo>.github.io`, zonder de naam van de repo. Voor een `ugent.be`-adres vraag je dit aan de DSA.
3. Wacht tot GitHub "DNS check successful" toont (tot 24 uur) en vink Enforce HTTPS aan.
4. Draai onder Actions "Publiceer site" met Run workflow. De links in de site gebruiken dan het nieuwe adres.
5. Zet in het beheerscherm bij Contact en instellingen "Testversie" uit, zodat Google de site mag tonen.

Verhuis de repo eerst als hij naar een andere eigenaar moet: het adres in stap 2 hangt daarvan af.

## Er loopt iets mis

- **Mijn wijziging staat niet online.** Kijk op GitHub onder Actions. Een rood kruisje betekent dat de bouw gestopt is; de vorige versie blijft dan gewoon online. Klik erop voor de foutmelding.
- **Ik wil iets terugdraaien.** Elke wijziging staat op GitHub onder Commits. Open ze om te zien wat er vroeger stond.
- **De kalender ververst niet meer.** GitHub kan de nachtelijke taak stilleggen als er 60 dagen niets in de repo verandert. Zet ze terug aan onder Actions, "Publiceer site". Met "Run workflow" ververs je meteen.

## Voor wie aan de code werkt

- `inhoud/`: alle teksten, foto's en documenten. `.pages.yml` beschrijft het beheerscherm.
- `bron/bouw.py` maakt de pagina's, `bron/vast/` bevat opmaak, script en lettertype.
- `bron/agenda_ics.py` maakt de agenda's om op te abonneren, `bron/vast/story.js` is de story-maker.
- `bron/haal_dsa.py` haalt de activiteiten op. De `REGELS` daarin bepalen of een titel een concert, auditie, repetitie of ledenactiviteit is.
- Lokaal bouwen: `pip install pillow`, `python3 bron/haal_dsa.py`, `python3 bron/bouw.py`. Het resultaat staat in `site/`; `voorbeeld.html` is de hele site in één bestand.
- `site/` staat niet in de repo. GitHub bouwt ze bij elke wijziging en zet ze op de branch `gh-pages`.
- Lettertype: Familjen Grotesk (Open Font License), lokaal meegeleverd.
