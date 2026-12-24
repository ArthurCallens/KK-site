#!/usr/bin/env python3
"""Bouwt de website in site/ uit de map inhoud/ (die je bewerkt via app.pagescms.org), plus voorbeeld.html (alles in één bestand).
Eerst eventueel bron/haal_dsa.py draaien voor de kalender. Foto's verkleinen vraagt Pillow: pip install pillow"""
import base64, json, os, re, shutil, sys
from html import escape as h
from io import BytesIO
from pathlib import Path
from urllib.parse import quote
import agenda_ics
ROOT = Path(__file__).parent.parent; SITE = ROOT/"site"; INHOUD = ROOT/"inhoud"
def lees(f):
    try: return json.loads((INHOUD/f).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e: sys.exit(f"FOUT in inhoud/{f}: {e}")
def let_op(t): print("LET OP:", t); os.environ.get("GITHUB_ACTIONS") and print(f"::warning::{t}")
def t(d, k): return str(d.get(k) or "").strip()

# de vorige kalendergegevens blijven bewaard, de rest wordt opnieuw gemaakt
bewaar = {n:(SITE/n).read_bytes() for n in ("dsa.js","dsa.json") if (SITE/n).exists()}
shutil.rmtree(SITE, ignore_errors=True); shutil.copytree(ROOT/"bron/vast", SITE); (SITE/"beeld").mkdir()
for n,b in bewaar.items(): (SITE/n).write_bytes(b)
if not bewaar: (SITE/"dsa.js").write_text("window.DSA={evenementen:[]};\n")

# ---------- foto's: elke grootte en elk formaat mag, hier worden ze klein genoeg voor het web ----------
def beeld(pad, breed=1500):
    """'/fotos/naam.jpg' -> 'beeld/naam.webp'. Ontbreekt de foto, dan ''."""
    if not pad: return ""
    bron = INHOUD/"fotos"/Path(str(pad)).name
    if not bron.exists(): let_op(f"foto {bron.name} bestaat niet"); return ""
    doel = SITE/"beeld"/(re.sub(r"[^a-z0-9_-]+","-",bron.stem.lower()).strip("-")+("" if bron.suffix==".webp" else "-"+bron.suffix[1:].lower())+".webp")
    if not doel.exists():
        if bron.suffix == ".webp" and bron.stat().st_size < 600_000: shutil.copy(bron, doel)
        else:
            from PIL import Image, ImageOps
            try: im = ImageOps.exif_transpose(Image.open(bron))
            except Exception as e: let_op(f"foto {bron.name} is niet leesbaar ({e})"); return ""
            im = im.convert("RGBA" if im.mode in ("RGBA","LA","P") else "RGB"); im.thumbnail((breed, breed*2)); im.save(doel, "WEBP", quality=80)
    return "beeld/"+doel.name
def adres(u):
    """Maakt van wat iemand intikt een bruikbare link."""
    u = (u or "").strip()
    if re.fullmatch(r"[^@\s/:]+@[^@\s/]+", u): return "mailto:"+u
    if re.match(r"(https?://|mailto:)", u): return u
    return "https://"+u if re.match(r"[\w-]+(\.[\w-]+)+", u) else ""
def links(l): return [(woord(t(x,"naam")) or t(x,"adres"), adres(x.get("adres"))) for x in l or [] if adres(x.get("adres"))]
def alineas(s): return "".join(f"<p>{h(a.strip(),False)}</p>" for a in re.split(r"\n\s*\n", s or "") if a.strip())

KLEUR = {"geel":("#fbea30","#2a0b12"),"bordeaux":("#a02738","#ffffff"),"groen":("#56ae33","#1c070c"),"oranje":("#f08500","#1c070c"),
         "rood":("#d42a0a","#ffffff"),"limoen":("#d1d709","#2a0b12"),"baksteen":("#b03d18","#ffffff"),"pruim":("#4a101e","#ffffff")}
EN = False   # wordt er een Engelse pagina gemaakt?
def T(nl, en): return en if EN else nl
def vertaald(d):
    """Legt de Engelse velden over de Nederlandse. Wat niet vertaald is, blijft Nederlands."""
    return d|{k:v for k,v in (d.get("en") or {}).items() if v} if EN else d
def tv(d, k): return (EN and t(d,k+"_en")) or t(d,k)
def uur(u): return re.sub(r"\b(\d{1,2})u(\d\d)?\b", lambda m: f"{m[1]}:{m[2] or '00'}", u) if EN else u
ENGELS = {"Website en inschrijven":"Website and registration","Contactformulier":"Contact form","Universiteit Gent":"Ghent University","Stad Gent":"City of Ghent",
    "Gentse Studentenraad":"Ghent Student Council","Dienst Studentenactiviteiten":"Student Activities Office (DSA)","Internationaal Konvent":"International Konvent",
    "Maandag":"Monday","Dinsdag":"Tuesday","Woensdag":"Wednesday","Donderdag":"Thursday","Vrijdag":"Friday","Zaterdag":"Saturday","Zondag":"Sunday"}
def woord(w): return ENGELS.get(w,w) if EN else w

def vereniging(k, d):
    d, eigen = vertaald(d), t(d,"inleiding")
    bg, fg = KLEUR.get(d.get("kleur"), KLEUR["bordeaux"])
    # taal waarin de tekst echt staat: zonder vertaling toont de Engelse pagina de gewone tekst
    lang = "en" if EN and t(d.get("en") or {},"inleiding") else d.get("taal") or "nl"
    return dict(naam=t(d,"naam"), kort=t(d,"kort") or t(d,"naam"), sub=t(d,"ondertitel"), doe=t(d,"categorie"), bg=bg, fg=fg, lead=t(d,"inleiding"), lang=lang,
        tekst=[(t(b,"kop"), t(b,"tekst")) for b in d.get("tekst") or []], feiten=[(t(x,"wat"), t(x,"info")) for x in d.get("feiten") or []], links=links(d.get("links")),
        logo=beeld(d.get("logo"),320), fotos=[(b, tv(x,"beschrijving")) for x in d.get("fotos") or [] if (b:=beeld(x.get("foto")))], verborgen=bool(d.get("verborgen")))
RUW = {}
for f in sorted((INHOUD/"verenigingen").glob("*.json"), key=lambda f: t(lees("verenigingen/"+f.name),"naam").casefold()):
    d = lees("verenigingen/"+f.name); k = f.stem
    if not re.fullmatch(r"[a-z0-9-]+", k) or k in ("index","bestuur","evenementen","therminal","kk","story","iedereen","en"): sys.exit(f"FOUT: de bestandsnaam '{f.name}' kan niet. Gebruik kleine letters, cijfers en streepjes.")
    if not t(d,"naam"): sys.exit(f"FOUT: verenigingen/{f.name} heeft geen naam")
    RUW[k] = d
    if not d.get("verborgen"):
        if not d.get("fotos"): let_op(f"{t(d,'naam')} heeft nog geen foto")
        if not t(d.get("en") or {},"inleiding") and d.get("taal")!="en": let_op(f"{t(d,'naam')} heeft nog geen Engelse tekst")
if all(d.get("verborgen") for d in RUW.values()): sys.exit("FOUT: er is geen enkele zichtbare vereniging")
CONTACT = lees("contact.json"); MAIL = t(CONTACT,"mail")
OUD = sorted(lees("oud-besturen.json"), key=lambda r: t(r,"jaar"), reverse=True)
ARCHIEF = "http://www.ugent.be/nl/univgent/collecties/archief/collectie/studenten/verenigingen/kk.html"
def som(l): return l[0] if len(l)==1 else ", ".join(l[:-1])+T(" en "," and ")+l[-1] if l else ""

def zet_taal(engels):
    """Vult alle gegevens in de gekozen taal in. Z: zichtbare verenigingen."""
    global EN, V, Z, TEL, HOME, BESTUUR, THERMINAL, WEEK
    EN = engels
    V = {k:vereniging(k,d) for k,d in RUW.items()}; Z = {k:v for k,v in V.items() if not v["verborgen"]}
    TEL = dict(enumerate(T("nul één twee drie vier vijf zes zeven acht negen tien elf twaalf","zero one two three four five six seven eight nine ten eleven twelve").split())).get(len(Z), str(len(Z)))
    HOME, BESTUUR, THERMINAL = (vertaald(lees(f+".json")) for f in ("home","bestuur","therminal"))
    WEEK = [(woord(t(r,"dag")), uur(t(r,"uur")), r["vereniging"], t(r,"zaal")) for r in lees("repetities.json") if r.get("vereniging") in Z]
zet_taal(False)

# ---------- logo: twee gespiegelde K's op een driehoeksrooster (O=buiten, L=midden, R=binnen) ----------
X = {"O":0,"L":.866,"R":1.732}; GAP=.337; B=2*1.732+GAP
C,BR,RO,OR,GE,LI,GR = "#a02738","#b03d18","#e53412","#f08500","#fbea30","#d1d709","#56ae33"
DRIE = [(C,"L0 L1 R.5"),(BR,"R.5 R1.5 L1"),(RO,"L1 L2 R1.5"),(OR,"R1.5 R2.5 L2"),(GE,"L2 L3 R2.5"),(LI,"O2.5 L2 L3"),(GR,"O2.5 O3.5 L3"),
        (BR,"L3 L4 O3.5"),(RO,"L3 L4 R3.5"),(OR,"R3.5 R4.5 L4"),(GE,"L4 L5 R4.5"),(LI,"L4 L5 O4.5"),(GR,"O4.5 O5.5 L5")]
def pad(p, spiegel, s=100):
    pts=[]
    for q in p.split():
        x,y=X[q[0]],float(q[1:]); x=B-x if spiegel else x
        pts.append(f"{x*s:.1f} {y*s:.1f}")
    return "M"+"L".join(pts)+"Z"
VB=f"0 0 {B*100:.0f} 550"
MERK=f'<svg viewBox="{VB}" aria-hidden="true">'+"".join(f'<path d="{pad(p,s)}"/>' for s in(0,1) for _,p in DRIE)+"</svg>"
def held():
    o=f'<svg viewBox="{VB}" role="img" aria-label="{T("Het logo van het Kultureel Konvent, gevuld met foto’s van theater, dans, harmonie en koor","The logo of the Kultureel Konvent, filled with photos of theatre, dance, concert band and choir")}"><defs>'
    im=""; vl=""
    dicht={0:{0,3,6,8,11},1:{0,3,5,9,12}}           # driehoeken die in het begin gekleurd zijn
    for s in(0,1):
        for deel,(a,b,y) in enumerate(((0,7,0),(7,13,3))):
            i=f"k{s}{deel}"; n=1+s+2*deel
            o+=f'<clipPath id="{i}"><path d="{"".join(pad(p,s) for _,p in DRIE[a:b])}"/></clipPath>'
            x=0 if not s else (1.732+GAP)*100
            hh=350 if deel==0 else 250
            foto=beeld((HOME.get("logofotos") or [])[n-1:n][0],700) if len(HOME.get("logofotos") or [])>=n else ""
            if foto: im+=f'<image href="{foto}" x="{x:.1f}" y="{y*100}" width="173.2" height="{hh}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{i})"/>'
        for j,(c,p) in enumerate(DRIE):
            c={GE:C,LI:GR}.get(c,c)                 # geel en limoen vallen weg op geel
            vl+=f'<path class="vlak" fill="{c}" style="opacity:{int(j in dicht[s])}" d="{pad(p,s)}"/>'
    return o+"</defs>"+im+vl+"</svg>"

NAV=[("index.html#verenigingen","Verenigingen","Societies"),("evenementen.html","Agenda","Calendar"),("Therminal.html","Therminal","Therminal"),("bestuur.html","Bestuur","Board"),("#contact","Contact","Contact")]
def ext(u): return "" if u.startswith("mailto") else ' target="_blank" rel="noopener"'
def lijst(l): return "<ul>"+"".join(f'<li><a href="{h(u)}"{ext(u)}>{h(n)}</a></li>' for n,u in l)+"</ul>"
def kleur(v): return f'--bg:{v["bg"]};--fg:{v["fg"]}'
NAMEN={k:dict(naam=v["naam"],kort=v["kort"],bg=v["bg"],fg=v["fg"]) for k,v in V.items() if k in Z}|{"kk":dict(naam="Kultureel Konvent",kort="KK",bg="#2a0b12",fg="#ffffff")}
def js(o): return json.dumps(o,ensure_ascii=False).replace("<","\\u003c")
DOMEIN=os.environ.get("DOMEIN","").strip()   # ingesteld op GitHub: Settings, Pages, Custom domain
BASIS=f"https://{DOMEIN}/" if DOMEIN else "https://{}.github.io/{}/".format(*os.environ.get("GITHUB_REPOSITORY","ArthurCallens/KK-site").split("/")).replace("https://ArthurCallens","https://arthurcallens")
EIGEN=[dict(datum=t(e,"datum")[:10],titel=t(e,"titel"),wie=e.get("vereniging") or "kk",soort=e.get("soort") or "podium",uur=t(e,"uur"),plaats=t(e,"plaats"),link=adres(e.get("link"))) for e in lees("evenementen.json") if t(e,"datum") and t(e,"titel") and (not e.get("vereniging") or e["vereniging"] in Z)]
(SITE/"evenementen.js").write_text("/* Automatisch gemaakt uit inhoud/evenementen.json */\nwindow.EVENEMENTEN="+js(EIGEN)+";\n",encoding="utf-8")
try: DSA=json.loads((SITE/"dsa.json").read_text(encoding="utf-8"))
except (OSError, ValueError): DSA={"evenementen":[]}; let_op("geen DSA-gegevens: draai eerst bron/haal_dsa.py")
IN_AGENDA=agenda_ics.schrijf(SITE/"agenda", DSA["evenementen"]+EIGEN, NAMEN, DSA.get("bijgewerkt"))
def abonneer(f, naam):
    """Links om een agenda toe te voegen; site.js past ze aan aan de keuze op de agendapagina."""
    u=BASIS+"agenda/"+f+".ics"; w=u.replace("https:","webcal:"); q=lambda x: quote(x,safe="")
    return [(T("Google Agenda","Google Calendar"),"https://calendar.google.com/calendar/render?cid="+q(w)),(T("Apple Agenda","Apple Calendar"),w),("Outlook",f"https://outlook.office.com/calendar/0/addfromweb?url={q(u)}&name={q(naam)}")]
def pagina(f, titel, oms, main, bg="#fff", fg="#2a0b12", verborgen=False, extra=""):
    nav="".join(f'<li><a href="{u}"{" aria-current=page" if u==f else ""}>{T(n,e)}</a></li>' for u,n,e in NAV)
    if f!="story.html": nav+=f'<li class="taal"><a href="{T("en/","../")}{f}" lang="{T("en","nl")}" hreflang="{T("en","nl")}">{T("English","Nederlands")}</a></li>'
    alt="" if f=="story.html" else "".join(f'<link rel="alternate" hreflang="{a}" href="{BASIS}{m}{f}">' for a,m in(("nl",""),("en","en/")))
    oms=re.sub(r"\s+"," ",oms)
    soc="".join(f'<a href="{h(adres(CONTACT.get(n.lower())))}" target="_blank" rel="noopener">{n}</a>' for n in("Instagram","Facebook") if adres(CONTACT.get(n.lower())))
    namen=js(NAMEN)
    return f'''<!DOCTYPE html>
<html lang="{T("nl-BE","en-GB")}">
<head>
<meta charset="utf-8">
<title>{h(titel)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{h(oms)}">
<meta property="og:title" content="{h(titel)}"><meta property="og:description" content="{h(oms)}"><meta property="og:image" content="{BASIS}{beeld(HOME.get("over_foto"))}">
{"<meta name=robots content=noindex>" if verborgen or CONTACT.get("testversie") else ""}<meta name="theme-color" content="{bg}">
{alt}<link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="stijl.css">
</head>
<body style="--kbg:{bg};--kfg:{fg}">
<a class="skip" href="#inhoud">{T("Naar de inhoud","Skip to content")}</a>
<header class="kop"><a class="merk" href="index.html">{MERK}<span>Kultureel<br>Konvent</span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="{T("Hoofdmenu","Main menu")}"><ul>{nav}</ul></nav></header>
<main id="inhoud">{main}</main>
<footer id="contact"><div>
<section><h2>Kultureel Konvent</h2><address>{h(t(CONTACT,"straat"))}<br>{h(t(CONTACT,"gemeente"))}</address>
<p class="groot"><a href="mailto:{MAIL}">{MAIL}</a></p>
<p class="soc">{soc}</p>
<p>{T("Rekeningnummer","Account number")} {h(t(CONTACT,"iban"))}<br>BIC {h(t(CONTACT,"bic"))}</p></section>
<section><h3>{T("Andere konventen","Other konvents")}</h3>{lijst(links(CONTACT.get("konventen")))}</section>
<section><h3>{T("In Gent","In Ghent")}</h3>{lijst(links(CONTACT.get("gent")))}</section>
</div><small>© Kultureel Konvent</small></footer>
<script>window.VERENIGINGEN={namen};window.KK_BRON="{BASIS}"</script>
<script src="dsa.js"></script><script src="evenementen.js"></script><script src="site.js"></script>{extra}
</body></html>'''

def week(kop):
    if not WEEK: return ""
    r="".join(f'<li><a href="{k}.html"><b>{h(d)}</b><b class="t">{h(u)}</b><b>{h(V[k]["naam"])}</b><span>{h(z)}</span></a></li>' for d,u,k,z in WEEK)
    return f'<section class="band week"><header><h2>{h(kop)}</h2><p>{h(som(list(dict.fromkeys(V[k]["naam"] for _,_,k,_ in WEEK))))} {T("repeteren elke week in studentenhuis","rehearse every week in student house")} De&nbsp;Therminal.</p></header><ul>{r}</ul></section>'

statuten=INHOUD/"bestanden"/Path(t(BESTUUR,"statuten") or "geen").name
if statuten.is_file(): shutil.copy(statuten, SITE/statuten.name)
else: let_op("het bestand met de statuten ontbreekt")

def paginas():
    P={}
    LEEG=f'''<div class="leeg"><h3>{T("Er staan nu geen nieuwe concerten of voorstellingen op de agenda.","There are no new concerts or performances on the calendar right now.")}</h3><p>{T("Volg ons op","Follow us on")} <a href="{h(adres(CONTACT.get("instagram")))}" target="_blank" rel="noopener">Instagram</a>{T(", of kijk op de pagina van een vereniging voor hun eigen kanalen.",", or visit the page of a society for their own channels.")}</p></div>'''
    # ---------- home ----------
    def foto_tegel(v): return f'<img src="{v["fotos"][0][0]}" alt="" loading="lazy">' if v["fotos"] else ""
    DOEN=dict(alles="everything",spelen="play",zingen="sing",dansen="dance",acteren="act",schrijven="write",tekenen="draw")
    chips="".join(f'<button type="button" data-k="{k}" aria-pressed="{str(k=="alles").lower()}">{T(k,DOEN[k]).capitalize()}</button>' for k in["alles"]+[d for d in["spelen","zingen","dansen","acteren","schrijven","tekenen"] if any(v["doe"]==d for v in Z.values())])
    tegels="".join(f'<a href="{k}.html" data-k="{v["doe"]}" style="{kleur(v)}"><figure>{foto_tegel(v)}</figure><div><h3>{h(v["naam"])}</h3><p>{h(v["sub"])}</p></div></a>' for k,v in Z.items())
    P["index.html"]=pagina("index.html","Kultureel Konvent",T("Cultuur voor en door studenten van de Universiteit Gent. "+TEL.capitalize()+" verenigingen voor muziek, zang, dans, theater en beeldende kunst.","Culture for and by students of Ghent University. "+TEL.capitalize()+" societies for music, singing, dance, theatre and visual arts."),f'''
<section class="held"><div><h1>{h(t(HOME,"titel"))}</h1>
<p>{h(t(HOME,"inleiding").replace("{aantal}",TEL.capitalize()))}</p>
<a class="knop pijl" href="#verenigingen">{T("Vind je vereniging","Find your society")}</a></div>{held()}</section>
<section id="verenigingen"><div class="kies"><h2>{h(t(HOME,"keuze"))}</h2><div class="chips" role="group" aria-label="{T("Kies een kunstvorm","Choose an art form")}">{chips}</div></div><div class="vouw">{tegels}</div></section>
{week(t(HOME,"repetities"))}
<section class="band proef" id="proef" hidden><header><h2>{h(t(HOME,"proef_titel") or T("Kom eens proberen","Come and try it"))}</h2>{alineas(HOME.get("proef_tekst"))}</header><ul></ul></section>
<section class="band agenda"><h2>{T("Agenda","Calendar")}</h2><div id="agenda-lijst" data-kort="1">{LEEG}</div><p class="meer"><a class="knop pijl" href="evenementen.html">{T("Alle evenementen","All events")}</a></p></section>
<section class="over"><img src="{beeld(HOME.get("over_foto"))}" alt="{T("Koor en orkest samen op het podium voor een volle zaal","Choir and orchestra together on stage in front of a full house")}" loading="lazy"><div><h2>{h(t(HOME,"over_titel"))}</h2>
{alineas(HOME.get("over_tekst"))}
<p><a href="bestuur.html">{T("Maak kennis met het bestuur","Meet the board")}</a></p></div></section>''',"#fbea30")

    # ---------- verenigingen ----------
    K=list(Z)
    for k,v in V.items():
        tk="".join((f"<h2>{h(kop,False)}</h2>" if kop else "")+alineas(tx) for kop,tx in v["tekst"])
        f="".join(f"<dt>{h(a)}</dt><dd>{h(b)}</dd>" for a,b in v["feiten"])
        c=lijst(v["links"]) if v["links"] else f'<p>{T("Vragen over deze vereniging? Mail het Konvent:","Questions about this society? E-mail the Konvent:")}</p><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul>'
        ft=v["fotos"]; lang=' lang="en"' if v["lang"]=="en" and not EN else ' lang="nl"' if v["lang"]=="nl" and EN else ""
        top=f'<img src="{ft[0][0]}" alt="{h(ft[0][1])}">' if ft else ""; logo=f'<img src="{v["logo"]}" alt="Logo {h(v["naam"])}">' if v["logo"] else ""
        strook=f'<section class="strook" style="--n:{len(ft)-1}">{"".join(f'<img src="{b}" alt="{h(a)}" loading="lazy">' for b,a in ft[1:])}</section>' if len(ft)>1 else ""
        ab=f'<div class="contact" lang="{T("nl","en")}"><h2>{T("Zet het in je agenda","Add it to your calendar")}</h2><ul>'+"".join(f'<li><a href="{h(u)}" target="_blank" rel="noopener">{n}</a></li>' for n,u in abonneer(k,v["naam"]))+"</ul></div>" if k in Z and k in IN_AGENDA else ""
        volg=""
        if k in Z:
            i=K.index(k); vor,vol=K[i-1],K[(i+1)%len(K)]
            volg=f'<nav class="volg" aria-label="{T("Andere verenigingen","Other societies")}"><a href="{vor}.html" style="{kleur(V[vor])}"><span>{T("Vorige","Previous")}</span>{h(V[vor]["naam"])}</a><a href="{vol}.html" style="{kleur(V[vol])}"><span>{T("Volgende","Next")}</span>{h(V[vol]["naam"])}</a></nav>'
        P[k+".html"]=pagina(k+".html",f'{v["naam"]} · Kultureel Konvent',v["lead"],f'''
<div{lang}><section class="top" style="{kleur(v)}"><div><h1{' class="lang"' if len(v["naam"])>8 else ""}>{h(v["naam"])}</h1><p class="sub">{h(v["sub"])}</p></div>{top}</section>
<section class="band blad"><div class="tekst"><p class="lead">{h(v["lead"],False)}</p>{tk}</div>
<aside>{logo}<dl>{f}</dl><div class="contact">{c}</div>{ab}</aside></section>
{strook}</div>
{volg}''',v["bg"],v["fg"],k not in Z)

    # ---------- agenda, Therminal, bestuur ----------
    P["evenementen.html"]=pagina("evenementen.html",T("Agenda","Calendar")+" · Kultureel Konvent",T("Concerten, voorstellingen en andere evenementen van de culturele studentenverenigingen in Gent.","Concerts, performances and other events by the cultural student societies in Ghent."),f'''
<section class="ptop"><h1>{T("Agenda","Calendar")}</h1><p>{T("Concerten, voorstellingen en andere evenementen van onze verenigingen.","Concerts, performances and other events by our societies. The societies write the titles themselves, so many are in Dutch.")}</p></section>
<section class="band kal" id="kalender" hidden><header><h2 class="maand" aria-live="polite"></h2><div><button type="button" class="vorige" aria-label="{T("Vorige maand","Previous month")}"></button><button type="button" class="volgende" aria-label="{T("Volgende maand","Next month")}"></button></div></header>
<div class="filter soorten" role="group" aria-label="{T("Soort activiteit","Type of activity")}"></div><div class="filter wie" role="group" aria-label="{T("Vereniging","Society")}"></div>
<div class="week-kop" aria-hidden="true">{"".join(f"<span>{d}</span>" for d in T("maandag dinsdag woensdag donderdag vrijdag zaterdag zondag","Monday Tuesday Wednesday Thursday Friday Saturday Sunday").split())}</div><ul class="dagen"></ul>
<p class="geen" hidden>{T("Geen activiteiten in deze maand met deze keuze.","No activities this month with this selection.")}</p></section>
<dialog id="dag" aria-labelledby="dag-titel"><button type="button" class="sluit">{T("Sluiten","Close")}</button><h2 id="dag-titel"></h2><div></div></dialog>
<section class="band abonneer" id="abonneren"><div><h2>{T("Zet het in je agenda","Add it to your calendar")}</h2><p>{T("Eén keer toevoegen volstaat. Nieuwe en gewijzigde activiteiten verschijnen daarna vanzelf.","You only need to add it once. New and changed activities then appear by themselves.")}</p></div>
<form><label>{T("Van wie?","Whose?")}<select name="wie"><option value="iedereen">{T("Alle verenigingen","All societies")}</option>{"".join(f'<option value="{k}">{h(v["naam"])}</option>' for k,v in Z.items() if k in IN_AGENDA)}</select></label>
<label class="vink"><input type="checkbox" name="alles">{T("Ook repetities en ledenactiviteiten","Include rehearsals and member activities")}</label>
<div class="knoppen">{"".join(f'<a class="knop" data-soort="{i}" href="{h(u)}" target="_blank" rel="noopener">{n}</a>' for i,(n,u) in enumerate(abonneer("iedereen","Kultureel Konvent Gent")))}<button type="button" class="kopie">{T("Kopieer de link","Copy the link")}</button></div>
<p class="klein">{T("Google Agenda toevoegen lukt alleen op een computer. Daarna staat het ook op je gsm.","Adding it to Google Calendar only works on a computer. After that it is on your phone too.")}</p></form></section>
<section class="band agenda"><h2>{T("Binnenkort","Coming up")}</h2><div id="agenda-lijst">{LEEG}</div><div id="agenda-voorbij" class="voorbij" hidden><h2 class="tussen">{T("Voorbij","Past")}</h2><div></div></div></section>''',"#f08500","#1c070c")
    P["Therminal.html"]=pagina("Therminal.html","De Therminal · Kultureel Konvent",T("Studentenhuis De Therminal: adres en wekelijkse repetities van GUHO, GUK, GUSO en GUDc.","Student house De Therminal: address and weekly rehearsals of GUHO, GUK, GUSO and GUDc."),f'''
<section class="ptop"><h1>De Therminal</h1><p>{h(t(THERMINAL,"inleiding"))}</p></section>
{week(T("Wekelijkse repetities","Weekly rehearsals"))}
<section class="band plek"><address>{h(t(CONTACT,"straat"))}<br>{h(t(CONTACT,"gemeente"))}</address><div>{alineas(THERMINAL.get("tekst"))}<a class="knop pijl" href="https://www.google.com/maps/search/?api=1&amp;query=Studentenhuis+De+Therminal+Gent" target="_blank" rel="noopener">{T("Open in Google Maps","Open in Google Maps")}</a></div></section>''',"#56ae33","#1c070c")
    def lid(p):
        foto,m=beeld(p.get("foto"),900),t(p,"mail")
        return "<li>"+(f'<img src="{foto}" alt="{h(t(p,"naam"))}">' if foto else "")+f'<div><h3>{h(t(p,"naam"))}</h3><p><strong>{h(tv(p,"functie"))}</strong></p><p>{h(tv(p,"over"))}</p>'+(f'<a href="mailto:{h(m)}">{h(m)}</a>' if m else "")+"</div></li>"
    ploeg="".join(lid(p) for p in BESTUUR.get("leden") or [])
    KOL=T(["Jaar","Voorzitter","Vicevoorzitter","Penningmeester","P.R."],["Year","President","Vice-president","Treasurer","PR"])
    oud="".join("<tr>"+"".join(f'<td data-l="{KOL[i]}">{h(t(r,c),False).replace("-","–") if i==0 else h(t(r,c),False)}</td>' for i,c in enumerate(("jaar","voorzitter","vicevoorzitter","penningmeester","pr")))+"</tr>" for r in OUD)
    P["bestuur.html"]=pagina("bestuur.html",T("Bestuur","Board")+" · Kultureel Konvent",T("Het bestuur van het Kultureel Konvent, de statuten en alle oud-besturen sinds 2000.","The board of the Kultureel Konvent, the statutes and all former boards since 2000."),f'''
<section class="ptop"><h1>{T("Het bestuur","The board")}</h1><p>{h(t(BESTUUR,"motto"))}</p></section>
<section class="band"><ul class="ploeg">{ploeg}</ul></section>
<section class="band doc"><h2>{T("Documenten","Documents")}</h2>
<div><h3>{T("Statuten","Statutes")}</h3><p>{h(t(BESTUUR,"statuten_info"))}</p><a class="knop" href="{h(statuten.name)}" target="_blank">{T("Lees de statuten (pdf)","Read the statutes (pdf)")}</a></div>
<div><h3>{T("Verslagen","Minutes")}</h3><p>{h(t(BESTUUR,"verslagen"))}</p><a class="knop" href="mailto:{MAIL}?subject=Verslagen%20Kultureel%20Konvent">{T("Vraag verslagen op","Request minutes")}</a></div>
<div><h3>{T("Aansluiten als vereniging","Joining as a society")}</h3><p>{h(t(BESTUUR,"aansluiten"))}</p></div></section>
<section class="band oud"><h2>{T("Oud-besturen","Former boards")}</h2><table class="stapel"><thead><tr>{"".join(f"<th>{c}</th>" for c in KOL)}</tr></thead><tbody>{oud}</tbody></table>
<p>{T("De voorzitters van vóór 2000, tot aan de oprichting in 1962, vind je in","You will find the presidents before 2000, back to the foundation in 1962, in")} <a href="{ARCHIEF}" target="_blank" rel="noopener">{T("het archief van de UGent","the UGent archive")}</a>{T(".", " (in Dutch).")}</p></section>''',"#d42a0a","#ffffff")

    return P
# Engels in en/, met dezelfde bestandsnamen; opmaak, foto's en gegevens deelt het met de Nederlandse site
zet_taal(True); (SITE/"en").mkdir()
for f,s in paginas().items():
    s=re.sub(r'(href|src)="(beeld/|stijl\.css|favicon\.ico|dsa\.js|evenementen\.js|site\.js|'+re.escape(statuten.name)+')',r'\1="../\2',s)
    (SITE/"en"/f).write_text(s,encoding="utf-8")
zet_taal(False); P=paginas()

# ---------- story-maker voor P.R. (niet in het menu) ----------
FOTOS={k:[dict(f=b,a=a) for b,a in v["fotos"]] for k,v in Z.items()}
handvat=re.search(r"instagram\.com/([\w.]+)",t(CONTACT,"instagram"))
P["story.html"]=pagina("story.html","Story-maker · Kultureel Konvent","Maak een Instagram-story van de komende activiteiten.",f'''
<section class="ptop"><h1>Story-maker</h1><p>Kies wat erop moet, download de afbeelding en zet ze op Instagram.</p></section>
<section class="band maker"><form id="maker">
<fieldset class="keuze"><legend>Wat wil je maken?</legend><label><input type="radio" name="vorm" value="een" checked>Eén activiteit</label><label><input type="radio" name="vorm" value="lijst">Overzicht</label></fieldset>
<fieldset class="keuze"><legend>Formaat</legend><label><input type="radio" name="maat" value="1920" checked>Story</label><label><input type="radio" name="maat" value="1350">Post</label></fieldset>
<fieldset><legend>Activiteiten</legend><p class="geen-ev" hidden>Er staat niets in de agenda. Voeg hieronder zelf iets toe.</p><ul id="keuzes"></ul>
<details><summary>Zelf iets toevoegen</summary><div class="eigen"><label>Titel<input name="e-titel"></label><label>Datum<input type="date" name="e-datum"></label><label>Uur<input name="e-uur" placeholder="20u00"></label><label>Plaats<input name="e-plaats"></label><label>Vereniging<select name="e-wie"><option value="kk">Kultureel Konvent</option>{"".join(f'<option value="{k}">{h(v["naam"])}</option>' for k,v in Z.items())}</select></label><button type="button" class="knop" id="toevoegen">Voeg toe</button><p role="status"></p></div></details></fieldset>
<label>Titel<input name="titel" maxlength="90"></label>
<div class="tijd alleen-een"><label>Uur<input name="uur" maxlength="20"></label><label>Plaats<input name="plaats" maxlength="60"></label></div>
<p class="alleen-een">Kijk het uur na: bij de DSA staat soms het uur waarop de zaal opengaat voor de opbouw.</p>
<fieldset class="alleen-een"><legend>Foto</legend><div id="fotos"></div><label class="knop">Eigen foto kiezen<input type="file" accept="image/*" id="upload"></label></fieldset>
<label>Onderaan<input name="onder" maxlength="40" value="{"@"+h(handvat[1]) if handvat else "Kultureel Konvent"}"></label></form>
<div class="uitkomst"><canvas id="doek" width="1080" height="1920" role="img" aria-label="Voorbeeld van je afbeelding"></canvas><div class="knoppen"><button type="button" class="knop" id="download">Download</button><button type="button" class="kopie" id="deel" hidden>Delen</button></div></div></section>''',"#a02738","#ffffff",True,f'<script>window.FOTOS={js(FOTOS)}</script><script src="story.js"></script>')

for f,s in P.items(): (SITE/f).write_text(s,encoding="utf-8")

# ---------- voorbeeld.html: hele site in één bestand, om te tonen of door te sturen ----------
def uri(p,m): return f"data:{m};base64,"+base64.b64encode(p.read_bytes()).decode()
def klein(p):
    try:
        from PIL import Image
        im=Image.open(p); im.thumbnail((1100,1100)); b=BytesIO(); im.save(b,"WEBP",quality=72); return "data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode()
    except ImportError: return uri(p,"image/webp")
beeld={"beeld/"+p.name:klein(p) for p in sorted((SITE/"beeld").glob("*.webp"))}
css=(SITE/"stijl.css").read_text().replace("fonts/familjen.woff2",uri(SITE/"fonts/familjen.woff2","font/woff2"))
body={f:[re.search(r"<title>(.*?)</title>",s)[1],re.search(r'<body style="(.*?)"',s)[1],re.sub(r'<li class="taal">.*?</li>',"",re.search(r"(?s)<body[^>]*>(.*?)<script>",s)[1]).replace(f'href="{statuten.name}"',f'href="{BASIS}{statuten.name}"')] for f,s in P.items() if f!="story.html" and (f[:-5] not in V or f[:-5] in Z)}
veilig=lambda o: json.dumps(o,ensure_ascii=False).replace("</","<\\/")
script=(SITE/"site.js").read_text().replace("\nstart();\n","\n")
(ROOT/"voorbeeld.html").write_text(f'''<!DOCTYPE html><html lang="nl-BE"><head><meta charset="utf-8"><title>Kultureel Konvent</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>{css}</style></head><body><div id="app"></div>
<script>window.VERENIGINGEN={js(NAMEN)};window.KK_BRON="{BASIS}";
{(SITE/"dsa.js").read_text()}
{(SITE/"evenementen.js").read_text()}
{script}
const PAG={veilig(body)},BEELD={veilig(beeld)};
function ga(doel){{let [f,a]=doel.split('#');f=f||window.nuPag||'index.html';
 if(f!==window.nuPag){{const [t,s,b]=PAG[f];document.title=t;document.body.style.cssText=s;
  document.getElementById('app').innerHTML=b.replace(/beeld\\/[\\w-]+\\.webp/g,m=>BEELD[m]||m);window.nuPag=f;start();}}
 const e=a&&document.getElementById(a);e?e.scrollIntoView({{behavior:'instant'}}):scrollTo({{top:0,behavior:'instant'}});}}
document.addEventListener('click',e=>{{const a=e.target.closest('a');if(!a)return;const u=a.getAttribute('href');if(/^(#|[\\w]+\\.html)/.test(u)){{e.preventDefault();try{{history.pushState(u,'')}}catch(_){{}}ga(u)}}}});
addEventListener('popstate',e=>ga(e.state||'index.html'));ga('index.html');</script></body></html>''',encoding="utf-8")
print(len(P),"pagina's, waarvan",len(P)-1,"ook in het Engels;", round((ROOT/"voorbeeld.html").stat().st_size/1e6,1),"MB voorbeeld")
