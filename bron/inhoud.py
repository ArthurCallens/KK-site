# Alle teksten en gegevens. Na een wijziging: python3 bron/bouw.py
MAIL = "kultureelkonvent@gmail.com"

# verborgen=True: de pagina blijft bestaan, maar wordt nergens getoond of gelinkt en niet door zoekmachines opgenomen
V = {
"atelier": dict(naam="Atelier Modelstudies", sub="Beeldende kunsten", doe="tekenen", bg="#fbea30", fg="#2a0b12",
  lead="Teken en schilder naar levend naaktmodel, zeven avondlessen lang.",
  tekst="""Je kiest één vaste avond: maandag, dinsdag, woensdag of donderdag, telkens van 19u tot 22u. In iedere les wordt een andere kunstenaar en diens techniek bestudeerd, telkens met andere materialen. Je leert omgaan met een breed spectrum aan technieken, materialen en thema's uit de beeldende kunst, met voldoende ruimte voor eigen interpretatie en experiment naargelang je persoonlijke ervaring en expertise.
## Voor wie
Kersverse nieuweling of atelier-ancien, beginner of gevorderde, of iets tussenin: iedereen is welkom en krijgt begeleiding op maat van onze professionele kunstdocenten.
## Wanneer
De lessen worden twee keer per academiejaar georganiseerd. Elk semester vindt er een lessenreeks plaats, gedurende zeven opeenvolgende weken.
## Prijs en materiaal
Een reeks kost €79 voor UGent-studenten en €99 voor anderen. Alle materiaal is inbegrepen, van houtskool tot olieverf en van canvas tot schort. Inschrijven doe je via de website van het atelier.""",
  feiten=[("Lessen","Ma, di, wo of do, 19u tot 22u"),("Reeks","7 weken, elk semester"),("Prijs","€79 (UGent), €99 (anderen)"),("Plaats","KASK & Conservatorium, Louis Pasteurlaan 2, Gent")],
  links=[("Website en inschrijven","https://ateliermodelstudie.wixsite.com/ateliermodelstudies"),("modelstudies@student.ugent.be","mailto:modelstudies@student.ugent.be"),("Instagram","https://www.instagram.com/atelier_modelstudies/"),("Facebook","https://www.facebook.com/groups/39628739425/")], alt=["Vier studenten tekenen staand aan werktafels, met modelstudies aan de muur","Lijntekening van een liggende figuur","Pasteltekening van een liggende figuur in geel en blauw"]),
"gudc": dict(naam="GUDc", sub="Gentse Universitaire Dansclub", doe="dansen", bg="#a02738", fg="#ffffff",
  lead="De eerste universitaire dansvereniging in België, met als missie de danssport te promoten onder de Gentse studenten.",
  tekst="""Ons aanbod bestaat uit vier verschillende dansstijlen: Ballroom & Latin, Modern, Urban en Girly.
## Workshops met andere verenigingen
We werken sinds academiejaar 2019-2020 ook soms samen met andere verenigingen om voor hun leden speciale dansworkshops te organiseren.
## Vragen?
Aarzel zeker niet om ons te contacteren via Facebook, Instagram, mail of postduif. Hopelijk tot in één van onze lessen!""",
  feiten=[("Stijlen","Ballroom & Latin, Modern, Urban, Girly"),("Repetitie","Donderdag 18u30, Podiumzaal/Trechterzaal")],
  links=[("gudc.be","http://gudc.be"),("info@gudc.be","mailto:info@gudc.be"),("Instagram","https://www.instagram.com/gudc_/"),("Facebook","https://www.facebook.com/GentseUniversitaireDansclub/")],
  alt=["Danseressen in een spiegelzaal tijdens een les modern","Danspaar onder gouden GUDC-ballonnen","Groep tijdens een urban-les","Danspaar van bovenaf gezien"]),
"guho": dict(naam="GUHO", sub="Gents Universitair Harmonie Orkest", doe="spelen", bg="#56ae33", fg="#1c070c",
  lead="Een 70-tal muzikanten die hun studies maar al te graag combineren met fantastisch gezellige, soms knotsgekke repetities op maandagavond.",
  tekst="""We noteren augustus 2009. Tussen pot en pint, chocolade(melk) en koffie, wordt een nieuwe culturele studentenvereniging geboren: het Gents Universitair Harmonie Orkest, ofwel GUHO! In aanvulling op de andere culturele verenigingen wil het GUHO een platform bieden aan muzikanten die een blaasinstrument of slagwerk spelen.
## Wat is een harmonie?
Een harmonieorkest of kortweg harmonie onderscheidt zich van een symfonisch orkest of fanfare door z'n bezetting en bijgevolg het repertoire. Koperblazers, houtblazers én slagwerkers zijn bij ons van harte welkom. Door de verscheidenheid aan instrumenten kunnen we een groot scala aan nuances verklanken. Onze enthousiaste dirigent, Dimitri Bracke, gidst ons door zowel originele werken uit het harmonierepertoire als moderne bewerkingen. Van groots 'lawijt' tot intimiteit … en hilariteit!
## Een semester bij GUHO
Naast de wekelijkse repetities zijn er de super repetitieweekends (één per semester) en de kers-op-de-taartconcerten (minstens één per semester). Tussendoor trekken we samen op zwier en zorgt het bestuur voor talrijke activiteiten, ter bevordering van de vriendschap én de muziek.
## Kom eens piepen
Ben je net als ons besmet door het beste virus ter wereld, het muziekvirus? Neem dan gauw een kijkje op onze website én kom langs op de kennismakingsrepetities.""",
  feiten=[("Repetitie","Maandag 20u00, Trechterzaal"),("Dirigent","Dimitri Bracke"),("Muzikanten","Een 70-tal"),("Opgericht","Augustus 2009")],
  links=[("guho.be","http://www.guho.be"),("info@guho.be","mailto:info@guho.be"),("Instagram","https://www.instagram.com/guho.gent/"),("Facebook","https://www.facebook.com/GUHO.be/")],
  alt=["Rij trompettisten van GUHO tijdens een concert","GUHO op het concertpodium","Het voltallige orkest met instrumenten, van bovenaf","GUHO-leden op een verkleedavond"]),
"guk": dict(naam="GUK", sub="Gents Universitair Koor", doe="zingen", bg="#f08500", fg="#1c070c",
  lead="Een 75-tal (oud-)(doctoraats)studenten van het Gentse hoger onderwijs, van polyfonie tot hedendaags-klassiek.",
  tekst="""Het Gents Universitair Koor werd in 2000 opgericht door enkele studenten die samen op verkenning gingen in de koormuziek. Het koor kwam tot bloei met de aanstelling van Joris Derder als dirigent in 2001. We wagen ons aan een breed repertoire, variërend van polyfonie, over barok en romantische werken, tot 20ste-eeuwse koorwerken, met de nadruk op hedendaags-klassieke en Belgische koormuziek.
## Concerten en reizen
Elk semester geven we één of meerdere concerten. Hiervoor repeteren we iedere dinsdagavond in de Therminal. De jaarlijkse buitenlandse concertreizen brachten het GUK al in New York en in half Europa, met als mooie hoogtepunten een optreden in de wonderlijke akoestiek van de San Marcobasiliek in Venetië, en een gouden medaille op het International Youth Music Festival in Bratislava in 2015. In 2022 gingen we met z'n allen naar Turkije, waarbij de helft van de groep ervoor koos om een vierdaags treintraject door Europa af te leggen om in Istanboel te raken. Wat een belevenis!
## Weekends
Elk semester staat er ook een weekend gepland. Dat is in de eerste plaats een repetitieweekend, waar de laatste hand wordt gelegd aan het repertoire. Er is uiteraard ook tijd voor plezier tijdens de ontspannende middagpauzes en traditionele avondactiviteiten. Hechte vriendschappen zijn een garantie als je in het GUK zit. Ze worden versterkt tijdens cafébezoekjes, GUK-cantussen, cocktailparty's …""",
  feiten=[("Repetitie","Dinsdag 19u45, Trechterzaal"),("Dirigent","Joris Derder"),("Leden","Een 75-tal"),("Opgericht","2000")],
  links=[("gentsuniversitairkoor.be","http://gentsuniversitairkoor.be"),("Contactformulier","http://gentsuniversitairkoor.be/contact/"),("Instagram","https://www.instagram.com/gentsuniversitairkoor/"),("Facebook","https://www.facebook.com/gentsuniversitairkoor/")],
  alt=["Zingend koor in paars licht, met pianist","Koorleden klappen voor de dirigent","Het koor voor een volle zaal","Koorleden steken de armen in de lucht op het podium"]),
"guso": dict(naam="GUSO", sub="Gents Universitair Symfonisch Orkest", doe="spelen", bg="#d42a0a", fg="#ffffff",
  lead="Een bruisend symfonisch studentenorkest, helemaal door én voor studenten.",
  tekst="""Behalve samen musiceren staat GUSO garant voor een aangename sfeer, een hoop vrienden en motiverende stages. Naast de repetities is er tijdens het semester nog een resem andere activiteiten, zoals pizzadates, knotsgekke verkleedrepetities en cocktailavonden. En als bekroning van al dat harde repeteerwerk staan er elk jaar meerdere concerten op het programma!
## Op stage
Elk semester vertrekken we met het volledige orkest op stage. De herfststage vindt plaats binnen België, de voorjaarsstage is traditioneel een buitenlandse stage. Zo ging GUSO onder andere al naar Boedapest, Toscane, Hamburg en het zuiderse Valencia.""",
  feiten=[("Repetitie","Woensdag 19u30, Trechterzaal"),("Stages","Herfst in België, voorjaar in het buitenland"),("Concerten","Meerdere per jaar")],
  links=[("guso.be","http://guso.be"),("info@guso.be","mailto:info@guso.be"),("Instagram","https://www.instagram.com/g.u.s.o/"),("Facebook","https://www.facebook.com/GentsUniversitairSymfonischOrkest/")],
  alt=["GUSO speelt onder leiding van de dirigent","Viool op tafel tijdens een repetitie","GUSO op het podium van een theaterzaal","Blazers van GUSO in zwart-wit"]),
"matrak": dict(naam="MaTRaK", sub="Studententheater", doe="acteren", bg="#d1d709", fg="#2a0b12",
  lead="Hét studententheater waar de theatre-kids van Gent samentroepen om toffe dingen te maken.",
  tekst="""Jaarlijks zoeken wij tijdens de zomermaanden bevlogen regisseurs die hun idee in vervulling willen zien gaan. In oktober plannen we twee auditiemomenten waarop de regisseurs hun spelers van dat jaar uitkiezen. Daarna worden de agenda's samengelegd en wordt een wekelijks repetitiemoment vastgelegd. Op het einde van het academiejaar tonen we met trots onze creatie aan vrienden, familie en sympathisanten.
Ervaring is bij MaTRaK helemaal niet nodig, het enige wat wij zoeken is bakken enthousiasme en een drang naar spelen. MaTRaK is dan ook veel meer dan toneel: we zijn een familie die elk jaar evolueert en verandert. Het enige wat vaststaat zijn de vriendschappen en de liefde voor theater.
## Liever geen jaar engagement?
Geen probleem, we hebben allemaal een slechte break-up doorgemaakt, we hebben allemaal bindingsangst. Als je het meer noncha wilt: kom dan naar onze Vrij Spel-sessies! Dat zijn gratis theatrale workshops waar elke student welkom is om samen met onbekenden een avond te spelen, begeleid door onze bevlogen leden.
## Zin om te acteren?
Volg ons op Instagram (@matrakgent) en hou de auditiedata van het aankomende academiejaar in de gaten. Succes!
## Zin om te regisseren?
Stuur ons tijdens de zomer een mail en blaas ons van onze sokken met je idee. Dan plannen we een moment waarop we jouw pitch en het regisseurschap bij MaTRaK bespreken.
## Eerst eens kijken?
Dan ben je van harte uitgenodigd om te komen kijken naar een van onze stukken. Kom achteraf gerust hallo zeggen aan een van de spelers of regisseurs en zeg dat je interesse hebt om ons het jaar daarna te vergezellen. De speeldata vind je ook op onze Instagram.
Heb je nog vragen? Twijfels? Haatreacties in caps lock? Stuur een mail of DM ons via Instagram. Welkom bij MaTRaK, welkom bij de leukste groep van Gent, welkom thuis.
Groetjes, het MaTRaK-bestuur""",
  feiten=[("Audities","Twee momenten in oktober"),("Voorstellingen","Einde van het academiejaar"),("Vrij Spel","Gratis workshops voor elke student"),("Ervaring","Niet nodig")],
  links=[("matrak.gent@gmail.com","mailto:matrak.gent@gmail.com"),("Instagram","https://www.instagram.com/matrakgent/"),("Facebook","https://www.facebook.com/MatrakGent/")],
  alt=["Spelers op scène met een protestbord 'Vive de verandering'","Spelers met witte plooikragen","De cast groet het publiek","Vier spelers in blauw licht"]),
"paasshow": dict(naam="Paasshow", sub="Show van de studenten geneeskunde, 3e bachelor", doe="acteren", bg="#b03d18", fg="#ffffff",
  lead="Een sprankelende mix van humor, muziek en theater, met een knipoog naar het studentenleven en de geneeskundige wereld.",
  tekst="""In de weken vooraf werken enthousiaste geneeskundestudenten samen aan sketches, zangnummers en dansacts, waarbij creativiteit en zelfspot centraal staan. Iedere editie van de jaarlijkse show krijgt een eigen thema, dat op originele wijze wordt uitgewerkt in decor, kostuums en regie.
## Op of naast het podium
Of je nu een doorwinterde showveteraan bent, een nieuwsgierige eerstejaars of gewoon zin hebt om te lachen met de geneeskundige miserie: iedereen is welkom, zowel op als naast het podium. De Paasshow biedt ruimte voor talent, plezier en verbondenheid, en vormt hét hoogtepunt van het tweede semester. Een traditie die je niet wil missen!""",
  feiten=[("Wanneer","Jaarlijks, tweede semester"),("Plaats","Capitole Gent"),("Door","Studenten UGent Geneeskunde"),("Op het podium","Sketches, zang en dans")],
  links=[("paasshow.be","https://www.paasshow.be"),("paasshowvzw@student.ugent.be","mailto:paasshowvzw@student.ugent.be")], alt=["Dansact met lift op het podium","Acrobaten in blauw tegenlicht","Zangers in avondkledij op een rij","Scène met rode mantels en live orkest"]),
"prometheus": dict(naam="Prometheus", sub="Creative writing in English", doe="schrijven", bg="#4a101e", fg="#ffffff", lang="en", verborgen=True,
  lead="A society for students who are interested in creative writing in the English language.",
  tekst="""Amongst others, we organise biweekly writing sessions, lectures with various people in the literary field, and an annual reading marathon.
If you love writing in English and want to do so in a small and cosy group, Prometheus is a perfect fit for you!""",
  feiten=[("Writing sessions","Biweekly"),("Reading marathon","Annual"),("Language","English")],
  links=[("prometheusgent@gmail.com","mailto:prometheusgent@gmail.com"),("Instagram","https://www.instagram.com/prometheusgent/"),("Facebook","https://www.facebook.com/PrometheusGent/"),("Twitter","https://twitter.com/prometheusgent")],
  alt=["Notebook with handwritten lines in red ink and a pen","Members in a classroom","Members wearing the society's ribbons","Two members at a stand with food"]),
"fanfare": dict(naam="Studentenfanfare Ghendt", sub="Studentenfanfare en studentenclub", doe="spelen", bg="#fbea30", fg="#2a0b12", verborgen=True,
  lead="De enige studentenclub binnen het Kultureel Konvent.",
  tekst="""De hoofdbezigheid van de studentenfanfare is het opluisteren van allerlei festiviteiten, gaande van cantussen tot galabals tot zelfs voetbalwedstrijden.
Naast al dat optreden amuseren de leden van Studentenfanfare Ghendt zich al eens bij het drinken van menig pils in hun stamcafé De Salamander of, zoals dat hoort bij een studentenclub, op hun eigen cantussen. Muzikanten die eigenlijk wel wat meer willen dan enkel achter een pupiter zitten en die graag écht plezier maken, vinden hier zeker hun goesting.""",
  feiten=[("Speelt op","Cantussen, galabals, voetbalwedstrijden"),("Stamcafé","De Salamander")],
  links=[("sfghendt.be","http://www.sfghendt.be"),("info@sfghendt.be","mailto:info@sfghendt.be"),("Instagram","https://www.instagram.com/studentenfanfare_ghendt"),("Facebook","https://www.facebook.com/StudentenfanfareGhendt/")],
  alt=["Blazers in witte jassen spelen in een kiosk","Drie blazers op straat","Uitgelaten fanfarelid met sombrero","De fanfare met vlaggen op en voor een kasteelmuur"]),
}

WEEK = [("Maandag","20u00","guho","Trechterzaal"),("Dinsdag","19u45","guk","Trechterzaal"),
        ("Woensdag","19u30","guso","Trechterzaal"),("Donderdag","18u30","gudc","Podiumzaal/Trechterzaal")]

BESTUUR = [
 ("arthur","Arthur Callens","Voorzitter","Bariton bij het Gents Universitair Koor. Tweede master engineering physics aan de Universiteit Gent.","arthur.callens@ugent.be"),
 ("hannes","Hannes Vanluchene","Vicevoorzitter","Bas bij het Gents Universitair Koor. Master electromechanical engineering aan de Universiteit Gent.","hannes.vanluchene@ugent.be"),
 ("yana","Yana Vantorre","Penningmeester","Hoorn bij het Gents Universitair Harmonie Orkest. Educatieve master gezondheidswetenschappen aan de UGent.","yana.vantorre@ugent.be"),
 ("brechje","Brechje Schoenmaekers","P.R. & activiteiten","Violist bij het Gents Universitair Symfonisch Orkest. Masterstudent japanologie.","brechje.schoenmaekers@ugent.be")]

# jaar | voorzitter | vicevoorzitter | penningmeester | p.r.
OUD = """2025-2026|Arthur Callens|Hannes Vanluchene|Yana Vantorre|Brechje Schoenmaekers
2024-2025|Céline Feys|Tristan Janssens|Seppe Vermeulen|Clement Deloof
2023-2024|Mara Verhaert|Marit De Kockere|Margaux Descan|Nele Lammerant
2022-2023|Mara Verhaert|Laura De Baetselier De Schrijver|Margaux Descan|Iris De Herdt
2021-2022|Laura De Baetselier De Schrijver|Iris De Herdt||
2020-2021|Alyssa Gheysens|Estée Vuylsteke|Laura De Baetselier De Schrijver|
2019-2020|Simon Tyberghien|Alyssa Gheysens|Estée Vuylsteke|
2018-2019|Tine Delmazure|Mathijs Maton|Bavo Derijcke|
2017-2018|Claus Decoo|Filip Deblaere|Wouter D'Haese|
2016-2017|Arne Min Jou|Esther Coorevits|Kaat Schuurmans|
2015-2016|Lisa Jonckheere|Toon Develtere|Kaat Schuurmans|
2014-2015|Lisa Jonckheere|||
2013-2014|Joachim Clabau|Lisa Jonckheere|Zyncke Lipkens|
2012-2013|Joachim Clabau|Lisa Jonckheere|Zyncke Lipkens|
2011-2012|Lisanne de Vries|||
2010-2011|Machteld Joly|||
2009-2010|Sarah Verschaeve|||
2008-2009|Janne Swaegers|||
2007-2008|Peter Van Vaerenbergh|||
2006-2007|Peter Van Vaerenbergh|||
2005-2006|Bram VanLerberghe|||
2004-2005|Dimitri Simoens|||
2003-2004|Dimitri Simoens|||
2002-2003|Maarten Sabbe|||
2001-2002|Bruno Debaenst|||
2000-2001|Bruno Debaenst|||"""
ARCHIEF = "http://www.ugent.be/nl/univgent/collecties/archief/collectie/studenten/verenigingen/kk.html"

KONVENTEN = [("Faculteiten Konvent","http://student.ugent.be/konventen/fk.php"),("Home Konvent","http://www.homekonvent.be"),("Internationaal Konvent","https://internationaalkonv.wixsite.com/internationalkonvent"),("Politiek en Filosofisch Konvent","https://pfk.ugent.be/"),("Senioren Konvent","https://www.skghendt.be/index/"),("Werkgroepen en Verenigingen Konvent","https://wvk.ugent.be/")]
GENT = [("Universiteit Gent","http://www.ugent.be"),("Dienst Studentenactiviteiten","http://dsa.ugent.be"),("Gentse Studentenraad","https://gentsestudentenraad.be"),("Schamper","http://www.schamper.ugent.be"),("Urgent.fm","http://urgent.fm/"),("Stad Gent","https://stad.gent")]
