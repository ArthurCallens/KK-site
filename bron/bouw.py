#!/usr/bin/env python3
"""Bouwt alle pagina's in site/ uit inhoud.py, plus voorbeeld.html (alles in één bestand)."""
import base64, json, re, sys
from html import escape as h
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from inhoud import *
Z = {k:v for k,v in V.items() if not v.get("verborgen")}   # zichtbare verenigingen
TEL = ["nul","één","twee","drie","vier","vijf","zes","zeven","acht","negen","tien","elf","twaalf"][len(Z)]
ROOT = Path(__file__).parent.parent; SITE = ROOT/"site"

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
MERK_KLEUR=MERK
for_kleur="".join(f'<path style="fill:{c}" d="{pad(p,s)}"/>' for s in(0,1) for c,p in DRIE)
MERK_KLEUR=f'<svg viewBox="{VB}" aria-hidden="true">{for_kleur}</svg>'
def held():
    o=f'<svg viewBox="{VB}" role="img" aria-label="Het logo van het Kultureel Konvent, gevuld met foto\'s van theater, dans, harmonie en koor"><defs>'
    im=""; vl=""
    dicht={0:{0,3,6,8,11},1:{0,3,5,9,12}}           # driehoeken die in het begin gekleurd zijn
    for s in(0,1):
        for deel,(a,b,y) in enumerate(((0,7,0),(7,13,3))):
            i=f"k{s}{deel}"; n=1+s+2*deel
            o+=f'<clipPath id="{i}"><path d="{"".join(pad(p,s) for _,p in DRIE[a:b])}"/></clipPath>'
            x=0 if not s else (1.732+GAP)*100
            hh=350 if deel==0 else 250
            im+=f'<image href="beeld/held-{n}.webp" x="{x:.1f}" y="{y*100}" width="173.2" height="{hh}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{i})"/>'
        for j,(c,p) in enumerate(DRIE):
            c={GE:C,LI:GR}.get(c,c)                 # geel en limoen vallen weg op geel
            vl+=f'<path class="vlak" fill="{c}" style="opacity:{int(j in dicht[s])}" d="{pad(p,s)}"/>'
    return o+"</defs>"+im+vl+"</svg>"

NAV=[("index.html#verenigingen","Verenigingen"),("evenementen.html","Agenda"),("Therminal.html","Therminal"),("bestuur.html","Bestuur"),("#contact","Contact")]
def ext(u): return "" if u.startswith("mailto") else ' target="_blank" rel="noopener"'
def lijst(l): return "<ul>"+"".join(f'<li><a href="{h(u)}"{ext(u)}>{h(n)}</a></li>' for n,u in l)+"</ul>"
def kleur(v): return f'--bg:{v["bg"]};--fg:{v["fg"]}'
NAMEN={k:dict(naam=v["naam"],bg=v["bg"],fg=v["fg"]) for k,v in V.items()}|{"kk":dict(naam="Kultureel Konvent",bg="#2a0b12",fg="#ffffff")}
def pagina(f, titel, oms, main, bg="#fff", fg="#2a0b12", verborgen=False):
    nav="".join(f'<li><a href="{u}"{" aria-current=page" if u==f else ""}>{n}</a></li>' for u,n in NAV)
    namen=json.dumps(NAMEN,ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<title>{h(titel)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{h(oms)}">
<meta property="og:title" content="{h(titel)}"><meta property="og:description" content="{h(oms)}"><meta property="og:image" content="https://kultureelkonvent.ugent.be/beeld/omslag.webp">
{"<meta name=robots content=noindex>" if verborgen else ""}<meta name="theme-color" content="{bg}">
<link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="stijl.css">
</head>
<body style="--kbg:{bg};--kfg:{fg}">
<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="kop"><a class="merk" href="index.html">{MERK}<span>Kultureel<br>Konvent</span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Hoofdmenu"><ul>{nav}</ul></nav></header>
<main id="inhoud">{main}</main>
<footer id="contact"><div>
<section><h2>Kultureel Konvent</h2><address>Hoveniersberg 24<br>9000 Gent</address>
<p class="groot"><a href="mailto:{MAIL}">{MAIL}</a></p>
<p class="soc"><a href="https://www.instagram.com/kultureelkonvent/" target="_blank" rel="noopener">Instagram</a><a href="https://www.facebook.com/KultureelKonvent/" target="_blank" rel="noopener">Facebook</a></p>
<p>Rekeningnummer BE12 7330 1036 5892<br>BIC KRED BE B</p></section>
<section><h3>Andere konventen</h3>{lijst(KONVENTEN)}</section>
<section><h3>In Gent</h3>{lijst(GENT)}</section>
</div><small>© Kultureel Konvent</small></footer>
<script>window.VERENIGINGEN={namen}</script>
<script src="dsa.js"></script><script src="evenementen.js"></script><script src="site.js"></script>
</body></html>'''

def week(kop):
    r="".join(f'<li><a href="{k}.html"><b>{d}</b><b class="t">{t}</b><b>{V[k]["naam"]}</b><span>{z}</span></a></li>' for d,t,k,z in WEEK)
    return f'<section class="band week"><header><h2>{kop}</h2><p>GUHO, GUK, GUSO en GUDc repeteren elke week in studentenhuis De&nbsp;Therminal.</p></header><ul>{r}</ul></section>'
LEEG='''<div class="leeg"><h3>Er staan nu geen nieuwe concerten of voorstellingen op de agenda.</h3><p>Volg ons op <a href="https://www.instagram.com/kultureelkonvent/" target="_blank" rel="noopener">Instagram</a>, of kijk op de pagina van een vereniging voor hun eigen kanalen.</p></div>'''

P={}
# ---------- home ----------
chips="".join(f'<button type="button" data-k="{k}" aria-pressed="{str(k=="alles").lower()}">{k.capitalize()}</button>' for k in["alles"]+[d for d in["spelen","zingen","dansen","acteren","schrijven","tekenen"] if any(v["doe"]==d for v in Z.values())])
tegels="".join(f'<a href="{k}.html" data-k="{v["doe"]}" style="{kleur(v)}"><figure><img src="beeld/{k}-1.webp" alt="" loading="lazy"></figure><div><h3>{h(v["naam"])}</h3><p>{h(v["sub"])}</p></div></a>' for k,v in Z.items())
P["index.html"]=pagina("index.html","Kultureel Konvent","Cultuur voor en door studenten van de Universiteit Gent. "+TEL.capitalize()+" verenigingen voor muziek, zang, dans, theater en beeldende kunst.",f'''
<section class="held"><div><h1>Cultuur voor en door studenten</h1>
<p>Het Kultureel Konvent is de koepel van de cultuurverenigingen aan de Universiteit Gent. {TEL.capitalize()} verenigingen, sinds 1962.</p>
<a class="knop pijl" href="#verenigingen">Vind je vereniging</a></div>{held()}</section>
<section id="verenigingen"><div class="kies"><h2>Waar heb je zin in?</h2><div class="chips" role="group" aria-label="Kies een kunstvorm">{chips}</div></div><div class="vouw">{tegels}</div></section>
{week("Vier avonden per week muziek en dans")}
<section class="band agenda"><h2>Agenda</h2><div id="agenda-lijst" data-kort="1">{LEEG}</div><p class="meer"><a class="knop pijl" href="evenementen.html">Alle evenementen</a></p></section>
<section class="over"><img src="beeld/omslag.webp" alt="Koor en orkest samen op het podium voor een volle zaal" loading="lazy"><div><h2>Kunst in al haar vormen</h2>
<p>Het Konvent brengt studenten in contact met kunst in al haar vormen en uitingen, en geeft hen de gelegenheid zich ook op cultureel of artistiek gebied te ontplooien.</p>
<p>Daarnaast behartigen we de belangen van de culturele studentenverenigingen en organiseren we gemeenschappelijke activiteiten voor onze leden.</p>
<p><a href="bestuur.html">Maak kennis met het bestuur</a></p></div></section>''',"#fbea30")

# ---------- verenigingen ----------
K=list(Z)
for k,v in V.items():
    t="".join(f"<h2>{h(r[3:],False)}</h2>" if r.startswith("## ") else f"<p>{h(r,False)}</p>" for r in v["tekst"].split("\n"))
    f="".join(f"<dt>{h(a)}</dt><dd>{h(b)}</dd>" for a,b in v["feiten"])
    c=lijst(v["links"]) if v["links"] else f'<p>Vragen over deze vereniging? Mail het Konvent:</p><ul><li><a href="mailto:{MAIL}">{MAIL}</a></li></ul>'
    al=v["alt"]; lang=f' lang="{v["lang"]}"' if "lang" in v else ""
    volg=""
    if k in Z:
        i=K.index(k); vor,vol=K[i-1],K[(i+1)%len(K)]
        volg=f'<nav class="volg" aria-label="Andere verenigingen"><a href="{vor}.html" style="{kleur(V[vor])}"><span>Vorige</span>{h(V[vor]["naam"])}</a><a href="{vol}.html" style="{kleur(V[vol])}"><span>Volgende</span>{h(V[vol]["naam"])}</a></nav>'
    P[k+".html"]=pagina(k+".html",f'{v["naam"]} · Kultureel Konvent',v["lead"],f'''
<div{lang}><section class="top" style="{kleur(v)}"><div><h1{' class="lang"' if len(v["naam"])>8 else ""}>{h(v["naam"])}</h1><p class="sub">{h(v["sub"])}</p></div><img src="beeld/{k}-1.webp" alt="{h(al[0])}"></section>
<section class="band blad"><div class="tekst"><p class="lead">{h(v["lead"],False)}</p>{t}</div>
<aside><img src="beeld/logo-{k}.webp" alt="Logo {h(v["naam"])}"><dl>{f}</dl><div class="contact">{c}</div></aside></section>
<section class="strook" style="--n:{len(al)-1}">{"".join(f'<img src="beeld/{k}-{j+1}.webp" alt="{h(a)}" loading="lazy">' for j,a in enumerate(al) if j)}</section></div>
{volg}''',v["bg"],v["fg"],k not in Z)

# ---------- agenda, Therminal, bestuur ----------
P["evenementen.html"]=pagina("evenementen.html","Agenda · Kultureel Konvent","Concerten, voorstellingen en andere evenementen van de culturele studentenverenigingen in Gent.",f'''
<section class="ptop"><h1>Agenda</h1><p>Concerten, voorstellingen en andere evenementen van onze verenigingen.</p></section>
<section class="band kal" id="kalender" hidden><header><h2 class="maand" aria-live="polite"></h2><div><button type="button" class="vorige" aria-label="Vorige maand"></button><button type="button" class="volgende" aria-label="Volgende maand"></button></div></header>
<div class="filter soorten" role="group" aria-label="Soort activiteit"></div><div class="filter wie" role="group" aria-label="Vereniging"></div>
<div class="week-kop" aria-hidden="true">{"".join(f"<span>{d}</span>" for d in "maandag dinsdag woensdag donderdag vrijdag zaterdag zondag".split())}</div><ul class="dagen"></ul>
<p class="geen" hidden>Geen activiteiten in deze maand met deze keuze. Repetities en lessen kun je hierboven aanzetten.</p></section>
<dialog id="dag" aria-labelledby="dag-titel"><button type="button" class="sluit">Sluiten</button><h2 id="dag-titel"></h2><div></div></dialog>
<section class="band agenda"><h2>Binnenkort</h2><div id="agenda-lijst">{LEEG}</div><div id="agenda-voorbij" class="voorbij" hidden><h2 class="tussen">Voorbij</h2><div></div></div></section>''',"#f08500","#1c070c")
P["Therminal.html"]=pagina("Therminal.html","De Therminal · Kultureel Konvent","Studentenhuis De Therminal: adres en wekelijkse repetities van GUHO, GUK, GUSO en GUDc.",f'''
<section class="ptop"><h1>De Therminal</h1><p>Studentenhuis De Therminal op de Hoveniersberg is samen met de Overpoort zowat het centrale punt in het Gentse verenigingsleven.</p></section>
{week("Wekelijkse repetities")}
<section class="band plek"><address>Hoveniersberg 24<br>9000 Gent</address><div><p>Je vindt er verschillende zalen en ruimtes die ter beschikking staan van de verenigingen. Ook het Kultureel Konvent maakt gretig gebruik van de beschikbare faciliteiten.</p><a class="knop pijl" href="https://www.google.com/maps/search/?api=1&amp;query=Studentenhuis+De+Therminal+Gent" target="_blank" rel="noopener">Open in Google Maps</a></div></section>''',"#56ae33","#1c070c")
ploeg="".join(f'<li><img src="beeld/{i}.webp" alt="{h(n)}"><div><h3>{h(n)}</h3><p><strong>{h(r)}</strong></p><p>{h(b)}</p><a href="mailto:{m}">{m}</a></div></li>' for i,n,r,b,m in BESTUUR)
KOL=["Jaar","Voorzitter","Vicevoorzitter","Penningmeester","P.R."]
oud="".join("<tr>"+"".join(f'<td data-l="{KOL[i]}">{h(c,False).replace("-","–") if i==0 else h(c,False)}</td>' for i,c in enumerate(r.split("|")))+"</tr>" for r in OUD.split("\n"))
P["bestuur.html"]=pagina("bestuur.html","Bestuur · Kultureel Konvent","Het bestuur van het Kultureel Konvent, de statuten en alle oud-besturen sinds 2000.",f'''
<section class="ptop"><h1>Het bestuur</h1><p>Wees niet bezig, wees productief.</p></section>
<section class="band"><ul class="ploeg">{ploeg}</ul></section>
<section class="band doc"><h2>Documenten</h2>
<div><h3>Statuten</h3><p>Laatst gewijzigd op 25 maart 2026.</p><a class="knop" href="statuten_kultk_2026.pdf" target="_blank">Lees de statuten (pdf)</a></div>
<div><h3>Verslagen</h3><p>De verslagen van onze vergaderingen vraag je op bij het bestuur.</p><a class="knop" href="mailto:{MAIL}?subject=Verslagen%20Kultureel%20Konvent">Vraag verslagen op</a></div>
<div><h3>Aansluiten als vereniging</h3><p>Elke studentenvereniging die door de UGent erkend is en waarvan de doelstellingen niet te veel overlappen met die van een ander lid, kan zich kandidaat stellen. De voorwaarden staan in artikel 3 van de statuten.</p></div></section>
<section class="band oud"><h2>Oud-besturen</h2><table class="stapel"><thead><tr>{"".join(f"<th>{c}</th>" for c in KOL)}</tr></thead><tbody>{oud}</tbody></table>
<p>De voorzitters van vóór 2000, tot aan de oprichting in 1962, vind je in <a href="{ARCHIEF}" target="_blank" rel="noopener">het archief van de UGent</a>.</p></section>''',"#d42a0a","#ffffff")

for f,s in P.items(): (SITE/f).write_text(s,encoding="utf-8")

# ---------- voorbeeld.html: hele site in één bestand, om te tonen of door te sturen ----------
def uri(p,m): return f"data:{m};base64,"+base64.b64encode(p.read_bytes()).decode()
from io import BytesIO
def klein(p):
    try:
        from PIL import Image
        im=Image.open(p); im.thumbnail((1100,1100)); b=BytesIO(); im.save(b,"WEBP",quality=72); return "data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode()
    except ImportError: return uri(p,"image/webp")
beeld={"beeld/"+p.name:klein(p) for p in sorted((SITE/"beeld").glob("*.webp"))}
css=(SITE/"stijl.css").read_text().replace("fonts/familjen.woff2",uri(SITE/"fonts/familjen.woff2","font/woff2"))
body={f:[re.search(r"<title>(.*?)</title>",s)[1],re.search(r'<body style="(.*?)"',s)[1],re.search(r"(?s)<body[^>]*>(.*?)<script>",s)[1].replace("statuten_kultk_2026.pdf","https://kultureelkonvent.ugent.be/statuten_kultk_2026.pdf")] for f,s in P.items() if f[:-5] not in V or f[:-5] in Z}
veilig=lambda o: json.dumps(o,ensure_ascii=False).replace("</","<\\/")
js=(SITE/"site.js").read_text().replace("\nstart();\n","\n")
(ROOT/"voorbeeld.html").write_text(f'''<!DOCTYPE html><html lang="nl-BE"><head><meta charset="utf-8"><title>Kultureel Konvent</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>{css}</style></head><body><div id="app"></div>
<script>window.VERENIGINGEN={veilig(NAMEN)};
{(SITE/"dsa.js").read_text()}
{(SITE/"evenementen.js").read_text()}
{js}
const PAG={veilig(body)},BEELD={veilig(beeld)};
function ga(doel){{let [f,a]=doel.split('#');f=f||window.nuPag||'index.html';
 if(f!==window.nuPag){{const [t,s,b]=PAG[f];document.title=t;document.body.style.cssText=s;
  document.getElementById('app').innerHTML=b.replace(/beeld\\/[\\w-]+\\.webp/g,m=>BEELD[m]);window.nuPag=f;start();}}
 const e=a&&document.getElementById(a);e?e.scrollIntoView({{behavior:'instant'}}):scrollTo({{top:0,behavior:'instant'}});}}
document.addEventListener('click',e=>{{const a=e.target.closest('a');if(!a)return;const u=a.getAttribute('href');if(/^(#|[\\w]+\\.html)/.test(u)){{e.preventDefault();try{{history.pushState(u,'')}}catch(_){{}}ga(u)}}}});
addEventListener('popstate',e=>ga(e.state||'index.html'));ga('index.html');</script></body></html>''',encoding="utf-8")
print(len(P),"pagina's;", round((ROOT/"voorbeeld.html").stat().st_size/1e6,1),"MB voorbeeld")
