#!/usr/bin/env python3
"""Haalt de activiteiten van onze verenigingen op bij de DSA (publieke API) en schrijft site/dsa.js en site/dsa.json.
Lukt het ophalen niet, dan blijven de vorige bestanden staan. Draait elke nacht via GitHub (.github/workflows/publiceer.yml)."""
import json, re, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

API = "https://dsa.ugent.be/api/activiteiten"
# naam bij de DSA -> naam op deze site, uit het veld "Naam bij de DSA" van elke zichtbare vereniging
WIE = {"kultk":"kk"}
for f in sorted((Path(__file__).parent.parent/"inhoud/verenigingen").glob("*.json")):
    v = json.loads(f.read_text(encoding="utf-8"))
    if (v.get("dsa") or "").strip() and not v.get("verborgen"): WIE[v["dsa"].strip()] = f.stem
BRUSSEL = ZoneInfo("Europe/Brussels")

# De eerste regel die past, bepaalt de soort. "weg" komt niet op de site.
REGELS = [
 ("weg",       r"^(opbouw|afbraak)|vergadering|^av ?\d|brainstorm|interviews|comité|verkiezing|praesidium|merch"),
 ("kennis",    r"auditi|try-?outs|proef|kennismaking|open repetitie|stemproe|vriendjesrepetitie|workshop|sing along|kultuurdag"),
 ("repetitie", r"^(?!.*\+ ?concert).*(repetitie|repitie|dansles|tekenles|training|b&l avond)"),
 ("leden",     r"frietjes|afterparty|cantus|weekend|na (het )?concert"),
 ("podium",    r"concert(?!reis)|voorstelling|paasshow \d|dansgala|expo|night of the music|festival|finale|kerstmarkt|kwis|quiz|try-out"),
]
def soort(titel, type_):
    if type_ == "Vergadering": return "weg"
    return next((s for s, r in REGELS if re.search(r, titel, re.I)), "leden")

def haal(wie, sinds):
    n, uit = 1, []
    while True:
        q = urllib.parse.urlencode({"association":wie,"page_size":100,"page":n,"start_time":sinds.strftime("%d-%m-%Y %H:%M")})
        with urllib.request.urlopen(urllib.request.Request(f"{API}?{q}", headers={"User-Agent":"kalender-sync"}), timeout=30) as r:
            p = json.load(r)["page"]
        nieuw = [e for e in p["entries"] if e["id"] not in {x["id"] for x in uit}]
        uit += nieuw
        if n >= p["total_pages"]: break
        if not nieuw: raise RuntimeError(f"{wie}: bladeren werkt niet meer")
        n += 1
    if len(uit) < p["total_entries"]: raise RuntimeError(f"{wie}: {len(uit)} van {p['total_entries']} gekregen")
    return uit

def main():
    nu = datetime.now(BRUSSEL); sinds = datetime(nu.year if nu.month >= 9 else nu.year-1, 9, 1)
    uit = []
    for dsa, wij in WIE.items():
        for e in haal(dsa, sinds):
            titel = re.sub(r"\s+", " ", re.sub(r"(?<=\w)&(?=\w)", " & ", e["title"] or "")).strip()
            s = soort(titel, e["type"])
            if s == "weg" or not titel or not e["public"]: continue
            van, tot = (datetime.fromisoformat(e[k].replace("Z","+00:00")).astimezone(BRUSSEL) for k in ("start_time","end_time"))
            # "Raccord + Concert": het beginuur is dat van de raccord, niet van het concert
            raccord = re.match(r"(raccord|repetitie) ?\+ ?", titel, re.I)
            if raccord: titel = titel[raccord.end():]
            link = e["infolink"] or ""
            uit.append({"id":str(e["id"]),"datum":van.strftime("%Y-%m-%d"),"tot":tot.strftime("%Y-%m-%dT%H:%M"),"uur":"" if raccord else van.strftime("%Hu%M"),
                        "titel":titel[0].upper()+titel[1:],"wie":wij,"soort":s,"plaats":re.sub(r"\s+"," ",e["location"] or "").strip(),
                        "link":link if re.match(r"https?://", link) else ""})
    if not uit: raise RuntimeError("geen activiteiten gekregen")
    uit.sort(key=lambda e:(e["datum"],e["uur"],e["titel"]))
    d = {"bijgewerkt":nu.strftime("%Y-%m-%d"),"evenementen":uit}
    site = Path(__file__).parent.parent/"site"; site.mkdir(exist_ok=True)
    tekst = json.dumps(d, ensure_ascii=False, separators=(",",":")).replace('},{','},\n{')
    (site/"dsa.json").write_text(tekst, encoding="utf-8")
    (site/"dsa.js").write_text("/* Automatisch gemaakt door bron/haal_dsa.py: niet zelf aanpassen */\nwindow.DSA="+tekst.replace("<","\\u003c")+";\n", encoding="utf-8")
    print(len(uit), "activiteiten opgehaald")
if __name__ == "__main__":
    try: main()
    except Exception as f: sys.exit(f"Ophalen mislukt, vorige gegevens blijven staan: {f}")
