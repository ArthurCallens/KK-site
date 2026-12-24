"""Maakt de agenda's waarop bezoekers zich kunnen abonneren (site/agenda/*.ics).
Per vereniging en voor iedereen samen: <naam>.ics (concerten, voorstellingen, audities, proeflessen) en <naam>-alles.ics (ook repetities en ledenactiviteiten)."""
import hashlib, re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
BRUSSEL = ZoneInfo("Europe/Brussels")
OPEN = ("podium", "kennis")

def tekst(s): return re.sub(r"\r?\n", r"\\n", re.sub(r"([\\;,])", r"\\\1", str(s)))
def vouw(r):
    """Regels mogen hoogstens 75 bytes lang zijn."""
    uit, nu = [], ""
    for c in r:
        if len((nu+c).encode()) > 74: uit.append(nu); nu = " "
        nu += c
    return "\r\n".join(uit+[nu])
def utc(d): return d.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

def tijden(e):
    dag = datetime.strptime(e["datum"], "%Y-%m-%d")
    try: tot = datetime.fromisoformat(e.get("tot") or "")
    except ValueError: tot = None
    m = re.search(r"(\d{1,2})\s*[uh:.]\s*(\d{2})?", e.get("uur") or "")
    if not m or int(m[1]) > 23 or int(m[2] or 0) > 59:   # geen uur bekend: hele dag
        eind = max(dag, (tot-timedelta(hours=6)).replace(hour=0, minute=0) if tot else dag)
        return [f"DTSTART;VALUE=DATE:{dag:%Y%m%d}", f"DTEND;VALUE=DATE:{eind+timedelta(days=1):%Y%m%d}"]
    van = dag.replace(hour=int(m[1]), minute=int(m[2] or 0))
    if not tot or tot <= van: tot = van+timedelta(hours=2)   # geen einduur bekend
    return ["DTSTART:"+utc(van.replace(tzinfo=BRUSSEL)), "DTEND:"+utc(tot.replace(tzinfo=BRUSSEL))]

def item(e, namen, stempel):
    kort = namen[e["wie"]]["kort"]; titel = e["titel"]
    if kort.lower() not in titel.lower(): titel = f"{kort}: {titel}"
    uid = e.get("id") or hashlib.sha1("|".join((e["wie"], e["datum"], e["titel"], e.get("plaats") or "")).encode()).hexdigest()[:16]
    r = ["BEGIN:VEVENT", f"UID:{uid}@kultureelkonvent", "DTSTAMP:"+stempel, *tijden(e), "SUMMARY:"+tekst(titel), "DESCRIPTION:"+tekst(namen[e["wie"]]["naam"])]
    if e.get("plaats"): r.append("LOCATION:"+tekst(e["plaats"]))
    if re.match(r"https?://\S+$", e.get("link") or ""): r.append("URL:"+e["link"])
    return r+["END:VEVENT"]

def schrijf(map_, evenementen, namen, bijgewerkt):
    """Geeft terug voor welke verenigingen er iets in de agenda staat."""
    map_.mkdir(exist_ok=True)
    stempel = (bijgewerkt or "2026-01-01").replace("-", "")+"T000000Z"
    ev = sorted((e for e in evenementen if e["wie"] in namen), key=lambda e: (e["datum"], e.get("uur") or "", e["titel"]))
    for wie in ["iedereen", *namen]:
        for eind, soorten in (("", OPEN), ("-alles", None)):
            l = [e for e in ev if wie in ("iedereen", e["wie"]) and (not soorten or e["soort"] in soorten)]
            if not l: l = [e for e in ev if wie == e["wie"]]   # bijvoorbeeld het Atelier, dat alleen lessen heeft
            naam = "Kultureel Konvent Gent" if wie in ("iedereen", "kk") else namen[wie]["naam"]
            r = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Kultureel Konvent//Agenda//NL", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:"+tekst(naam),
                 "X-WR-TIMEZONE:Europe/Brussels", "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H"]
            for e in l: r += item(e, namen, stempel)
            (map_/f"{wie}{eind}.ics").write_bytes(("\r\n".join(vouw(x) for x in r+["END:VCALENDAR"])+"\r\n").encode())
    return {e["wie"] for e in ev}
