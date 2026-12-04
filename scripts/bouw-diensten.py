"""Bouwt de acht dienstenpagina's (site/*.html) uit content/diensten.json.
Kop, menu en voet komen uit site/index.html, zodat ze overal gelijk blijven.
Draaien na elke tekstwijziging: python3 scripts/bouw-diensten.py"""
import json, html, re, pathlib, urllib.parse
root = pathlib.Path(__file__).resolve().parent.parent
site = root / "site"
data = json.loads((root / "content" / "diensten.json").read_text())
idx = (site / "index.html").read_text()
kop = idx[idx.index('<header class="top">'):idx.index('</script>') + 9]
kop = kop.replace('href="diensten.html">', 'href="diensten.html" aria-current="page">', 1)
voet = idx[idx.index('<footer class="voet">'):idx.index('</footer>') + 9]
e = lambda t: html.escape(t, quote=True)
AAN = ' class="aan" aria-current="page"'
def heel(t):  # koppeltekenwoorden niet afbreken
    return re.sub(r"(?<![\w-])([\wéÉ]+-[\wé]+)(?![\w-])", r'<span class="heel">\1</span>', e(t))

SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1.1 2.7.1.2 1.8 2.8 4.4 3.9 1.7.7 2.3.8 3.1.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2l-.8-.3Z"/></svg>'
def waknop(tekst, bericht):
    return f'<span class="wa-plus"><a class="wa" href="https://wa.me/31624560220?text={urllib.parse.quote(bericht)}" target="_blank" rel="noopener" data-whatsapp>{SVG}<span>{e(tekst)}</span><i aria-hidden="true">→</i></a><a class="mail-ook" href="aanvraag.html">of vertel over je event</a></span>'

def blok(b):
    if "producten" in b:
        def fig(p):
            beelden = p.get("beelden") or [p["beeld"]]
            imgs = "".join(f'<img src="{e(bl)}" alt="{e(p["naam"])}" loading="lazy">' for bl in beelden)
            if len(beelden) > 1: imgs = f'<div class="duo">{imgs}</div>'
            if p.get("link") and p["link"]["href"].startswith("#"):  # anker op dezelfde pagina: subtiel op het beeld
                link = ""
                imgs = f'<span class="pbeeld">{imgs}<a class="bekijk-op" href="{e(p["link"]["href"])}">{e(p["link"]["tekst"])}<i aria-hidden="true">↓</i></a></span>'
            else:
                link = f'<a class="bekijk" href="{e(p["link"]["href"])}" target="_blank" rel="noopener">{e(p["link"]["tekst"])} ↗</a>' if p.get("link") else ""
            cls = ("breed" if len(beelden) > 1 else "") + (" vul" if p.get("vul") else "")
            breed = f' class="{cls.strip()}"' if cls.strip() else ""
            ss = p.get("specsheet")  # link naar de specsheet van de fabrikant, achter de productnaam
            if isinstance(ss, str): ss = [{"naam": "", "href": ss}]
            spec = "".join(f' <a class="spec" href="{e(x["href"])}" target="_blank" rel="noopener">Specs{e(" " + x["naam"]) if x["naam"] else ""}</a>' for x in (ss or []))
            if p.get("specs"):  # productpagina van de fabrikant waar de specsheet staat
                spec += f' <a class="spec" href="{e(p["specs"])}" target="_blank" rel="noopener">Specs</a>'
            return f'<figure{breed}>{imgs}<figcaption><strong>{e(p["naam"])}{spec}</strong><span class="regel">{e(p["regel"]).replace(chr(10), "<br>")}</span>{link}</figcaption></figure>'
        rijen = b.get("rijen")  # bv. [3,2,2]: tegels per rij op desktop; daarna rijen zo breed als de laatste
        if rijen:
            spans = []
            for n in rijen: spans += [12 // n] * n
            while len(spans) < len(b["producten"]): spans.append(12 // rijen[-1])
            items = "".join(fig(p).replace("<figure", f'<figure style="--s:{sp}"', 1) for p, sp in zip(b["producten"], spans))
            return f'<section class="producten rijen" aria-label="Producten">{items}</section>'
        items = "".join(fig(p) for p in b["producten"])
        return f'<section class="producten" aria-label="Producten">{items}</section>'
    ps = "".join(f"<p>{e(t)}</p>" for t in b["tekst"])
    if b.get("merkiconen"):  # klein merkicoon voor Spotify en Tidal in de lopende tekst
        ps = ps.replace("Spotify", '<span class="merk merk-spotify">Spotify</span>').replace("Tidal", '<span class="merk merk-tidal">Tidal</span>')
    ps += b.get("html_na", "")
    if b.get("beeld"):  # beeld boven de tekst in het blok (bv. Coffee cuts, Radio-mixes)
        ps = f'<figure class="blok-beeld"><img src="{e(b["beeld"])}" alt="{e(b.get("beeld_alt", ""))}" loading="lazy"></figure>' + ps
    kop = f'<h3 class="blok-kop">{e(b["kop"]).replace(chr(10), "<br>")}</h3>' if b.get("kop") else ""
    cls = "case-section donker" if b.get("donker") else "case-section"
    anker = f' id="{e(b["id"])}"' if b.get("id") else ""
    return f'<article class="{cls}"{anker}><h2>{e(b["label"]).upper()}</h2><div>{kop}{ps}</div></article>'

volgorde = data["paginas"]
# Kop met beeldband en keuzemenu (4 dec): een lage, brede uitsnede die laat zien wat het menu zegt, met het keuzemenu erover
# (zelfde vorm als op de overzichtspagina). De kernzin staat er als ondertitel onder. Zelfde vier groepen als de homepage.
# Vervangt de bolletjes, de tab "Alle producten" en het kader met de paginanaam.
PK_GROEPEN = [("Geluid", ("high-end-audio.html", "booth-dj-gear.html")), ("Licht", ("atmospheric-lighting.html", "dancefloor-lighting.html", "vintage-lighting.html")),
              ("Muziek", ("artiesten.html", "custom-dj-mix.html")), ("Advies", ("communicatieadvies.html", "aankoopadvies.html"))]
PK_NAAM = {"custom-dj-mix.html": "Coffee cuts & dj-mixes"}  # kortere naam in de kop en in het menu
# per pagina: beeld, alt, uitsnede (object-position), regel onder de naam. De uitsnede is op het oog gekozen: bekijk de pagina na een wissel van beeld.
PK_BEELD = {
    "high-end-audio.html": ("img/diensten/rcf-zaal.jpg", "RCF line array boven een podium in blauw licht", "center 45%", "RCF KX en Brooklyn Audio"),
    "booth-dj-gear.html": ("img/diensten/euphonia.jpg", "AlphaTheta Euphonia rotary mixer in rood licht", "center 34%", "CDJ-3000X, V10, Euphonia, WARM2 en booth"),
    "atmospheric-lighting.html": ("img/case-productpresentatie.jpg", "Sneakers op verlichte plateaus onder theaterspots, in een hal met blauw licht", "center 35%", "accu-washlights, theaterspots, hazer"),
    "dancefloor-lighting.html": ("img/diensten/dansvloerlicht-beams.jpg", "Rode en blauwe lichtbundels van moving heads", "center 50%", "hybride moving heads en lichtshows"),
    "vintage-lighting.html": ("img/diensten/astrodisco-breed.jpg", "Clay Paky Astrodisco", "center 75%", "Astrodisco en Golden Scan"),
    "artiesten.html": ("img/case-creativegrounds.jpg", "Gasten dansen met een glas wijn in de hand, een saxofonist speelt op de voorgrond", "center 35%", "vocalist, saxofonist, percussionist"),
    "custom-dj-mix.html": ("img/diensten/coffee-cuts.jpg", "Coffee cuts: glas koffie op een vinylplaat in de zon", "center 78%;--pm:center 100%;--zm:1.5;--zo:62% 100%", "playlists of een live dj voor je koffiebar of bar"),
    "communicatieadvies.html": ("img/diensten/communicatieadvies-tegel.jpg", "Maarten Versteeg", "center 20%", "boodschap, speeches, uitnodigingen, video"),
    "aankoopadvies.html": ("img/diensten/aankoopadvies-meting.jpg", "Akoestische meting van een speaker in een meetkamer", "center 50%", "licht en geluid, merkonafhankelijk, voor venues"),
}
PK_JS = ("<script>(function(){var k=document.querySelector('.pk-knop'),m=document.getElementById('pk-menu');if(!k||!m)return;"
         "function zet(o){k.setAttribute('aria-expanded',o);m.hidden=!o}"
         "k.addEventListener('click',function(e){e.stopPropagation();zet(m.hidden)});"
         "document.addEventListener('click',function(e){if(!m.hidden&&!m.contains(e.target))zet(false)});"
         "document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!m.hidden){zet(false);k.focus()}})})();</script>")
def pk_naam(it): return PK_NAAM.get(it["bestand"], it["titel"])
def kop_keuze(i):
    """Beeldband met keuzemenu (h1). De pijlen staan er onzichtbaar bij: het vegen op mobiel gebruikt ze."""
    v, n = volgorde[i - 1], volgorde[(i + 1) % len(volgorde)]
    nu = volgorde[i]
    op = {it["bestand"]: it for it in volgorde}
    beeld, alt, pos, sub = PK_BEELD[nu["bestand"]]
    rijen = ""
    for naam, bestanden in PK_GROEPEN:
        rijen += f'<li class="pk-groep">{naam}</li>'
        for b in bestanden:
            rijen += f'<li><a href="{e(b)}"{" aria-current=\"page\"" if b == nu["bestand"] else ""}><span class="pk-t">{e(pk_naam(op[b]))}</span></a></li>'
    veeg = (f'<nav class="zijnav kk-veeg" aria-hidden="true"><a class="pijl" href="{e(v["bestand"])}" tabindex="-1">←</a><a class="pijl" href="{e(n["bestand"])}" tabindex="-1">→</a></nav>')
    return (f'{veeg}<div class="kb-band"><div class="kb-beeld"><img src="{e(beeld)}" alt="{e(alt)}" style="--p:{pos}"></div>'
            f'<h1 class="kb-kies"><span class="pk"><button type="button" class="pk-knop kb-knop" aria-expanded="false" aria-controls="pk-menu">'
            f'<span class="kb-titel"><span class="pk-t">{e(pk_naam(nu))}</span></span><small class="kb-sub">{e(sub)}</small><i aria-hidden="true"></i></button>'
            f'<ul class="pk-menu" id="pk-menu" hidden>{rijen}</ul></span></h1></div>')

# Uitschuifpaneel "Alle producten" (alleen desktop, besluit 30 okt 2026): tab links, paneel schuift over de pagina. Gedrag in site/ps.js.
DIENSTEN = {"communicatieadvies.html", "artiesten.html", "custom-dj-mix.html", "aankoopadvies.html"}
def paneel(i):
    def lijst(items):
        return "".join(f'<a href="{e(it["bestand"])}"{AAN if it is volgorde[i] else ""}><span class="ps-t">{e(it["titel"])}</span></a>' for it in items)
    prod = [it for it in volgorde if it["bestand"] not in DIENSTEN]
    dien = [it for it in volgorde if it["bestand"] in DIENSTEN]
    return ('<button class="ps-tab" type="button" aria-expanded="false" aria-controls="ps" aria-label="Open het overzicht van producten en diensten"><span class="ps-tab-t">Alle producten</span><i aria-hidden="true">›</i></button>'
            '<div class="ps-scherm" hidden></div>'
            '<aside class="ps" id="ps" aria-label="Producten en diensten" hidden><div class="ps-kop"><span class="ps-titel">Producten en diensten</span><button class="ps-dicht" type="button" aria-label="Sluiten">×</button></div>'
            f'<div class="ps-groep"><span class="ps-k">Producten</span>{lijst(prod)}</div>'
            f'<div class="ps-groep"><span class="ps-k">Diensten</span>{lijst(dien)}</div>'
            '<a class="ps-alles" href="diensten.html"><span class="ps-t">Overzicht van alles</span> →</a></aside>'
            '<script src="ps.js" defer></script>')

for i, pg in enumerate(data["paginas"]):
    pos = f' style="object-position:{e(pg["beeld_positie"])}"' if pg.get("beeld_positie") else ""
    # intro direct onder de kop, dan de productrij
    prod = [b for b in pg["blokken"] if "producten" in b]
    rest = [b for b in pg["blokken"] if "producten" not in b]
    producten = "".join(blok(b) for b in prod)
    blokken = "".join(blok(b) for b in rest)
    # opeenvolgende case-sections samen in één case-sections-wrapper
    blokken = re.sub(r'((?:<article class="case-section"[^>]*>.*?</article>)+)', r'<section class="case-sections">\1</section>', blokken, flags=re.S)
    links = "".join(f'<a href="{e(l["href"])}">{e(l["tekst"])} →</a>' for l in pg.get("links", []))
    cta = ""
    if pg.get("cta", True):
        knop = pg.get("cta_tekst", "Vraag een voorstel aan")
        bericht = pg.get("cta_bericht", f"Hoi Maarten, ik wil graag een voorstel voor {pg['titel'].lower()} voor mijn event.")
        if pg.get("cta_formulier"):  # eigen knoptekst, maar naar het formulier
            cta = f'<p class="knoprij cta-intro"><a class="wa" href="aanvraag.html"><span>{e(pg["cta_formulier"])}</span><i aria-hidden="true">→</i></a></p>'
        elif pg.get("cta_tekst"):  # eigen knoptekst (dj boeken, mix aanvragen): WhatsApp blijft de knop
            cta = f'<p class="knoprij cta-intro">{waknop(knop, bericht)}</p>'
        else:  # "Vraag een voorstel aan": naar het aanvraagformulier, WhatsApp als tekstlink (besluit 28 okt)
            cta = (f'<p class="knoprij cta-intro"><span class="wa-plus"><a class="wa" href="aanvraag.html"><span>{e(knop)}</span><i aria-hidden="true">→</i></a>'
                   f'<a class="mail-ook" href="https://wa.me/31624560220?text={urllib.parse.quote(bericht)}" target="_blank" rel="noopener" data-whatsapp>of stel je vraag via WhatsApp</a></span></p>')
    if pg.get("intro_beeld"):  # intro met portret ernaast (zoals het prijsstuk)
        intro = (f'<section class="quick quick-breed intro-met-beeld"><div><p>{e(pg["intro"])}</p>{cta}</div>'
                 f'<figure><img src="{e(pg["intro_beeld"])}" alt="{e(pg.get("intro_beeld_alt", ""))}"></figure></section>')
    else: intro = (f'<section class="quick quick-breed"><p>{e(pg["intro"])}</p>{cta}</section>' if pg.get("intro") else (f'<section class="quick quick-breed">{cta}</section>' if cta else ""))
    beschrijving = pg.get("intro") or next((t for b in pg["blokken"] for t in b.get("tekst", [])), pg["kernzin"])
    main = f'''<main class="wrap">
<section class="casehead"><a class="crumb" href="diensten.html"><span class="sectie">Producten</span></a>{kop_keuze(i)}<p class="kk-sub">{heel(pg["kernzin"])}</p>{('<p class="kop-knop">'+pg["kop_knop"]+'</p>') if pg.get("kop_knop") else ''}{PK_JS}</section>
{intro}
{producten}
{blokken}
{('<nav class="verwijzingen" aria-label="Verder lezen">'+links+'</nav>') if links else ''}
</main>'''
    doc = f'''<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(beschrijving[:155])}"><title>{e(pg["titel"])} · HEAR</title><link rel="stylesheet" href="home.css"><link rel="stylesheet" href="styles.css?v=20261204c"></head><body class="pagina">
{kop}
{main}
{voet}
</body></html>'''
    (site / pg["bestand"]).write_text(doc)
    print("ok", pg["bestand"])
