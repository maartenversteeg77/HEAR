#!/usr/bin/env python3
"""Proef (4 dec): het blok 'Hoogwaardige producten en diensten' op de homepage zonder dubbele tabfilter.
Bouwt drie proefkopieën van de homepage; alleen dat blok is anders:
  proef-producten-raster.html   zes ingangen als raster, alles tegelijk zichtbaar, geen filter
  proef-producten-tabs.html     drie schakelaars naast elkaar (Geluid, Licht, Diensten) met de tegels eronder
  proef-producten-vier.html     vier schakelaars (Geluid, Licht, Muziek, Advies)
Gemaakt uit de echte homepage, dus draai dit script als laatste in de build.
Niet gelinkt vanaf de site, noindex. De echte homepage blijft ongewijzigd."""
import pathlib, re, sys, html
site = pathlib.Path(__file__).resolve().parent.parent / "site"
s = (site / "index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="productlijst[^"]*".*?</section>', s, re.S)
if not m: sys.exit("NIET GEVONDEN: blok productlijst in index.html")
e = html.escape

# titel, ondertitel, link, beeld, alt, (optioneel) object-position
T = {
 "geluid": ("Geluid", "RCF KX en Brooklyn Audio", "high-end-audio.html", "img/diensten/kx-serie-familie.jpg", "RCF KX-serie: drie topkasten naast elkaar", ""),
 "dj": ("Dj-gear", "CDJ-3000X, V10, Euphonia, WARM2 en booth", "booth-dj-gear.html", "img/diensten/euphonia.jpg", "AlphaTheta Euphonia rotary mixer in rood licht", ""),
 "licht": ("Licht", "sfeerlicht, dansvloerlicht en 90's vintage licht", "diensten.html", "img/diensten/dansvloerlicht-beams.jpg", "Rode en blauwe lichtbundels van moving heads", ""),
 "sfeer": ("Sfeer\u00adlicht", "accu-washlights, theaterspots, hazer", "atmospheric-lighting.html", "img/diensten/pixelpars.jpg", "ADJ ElectraPix Par 7 met lichtzuilen en bol", ""),
 "dansvloer": ("Dansvloer\u00adlicht", "hybride moving heads en lichtshows", "dancefloor-lighting.html", "img/diensten/dansvloerlicht-beams.jpg", "Rode en blauwe lichtbundels van moving heads", ""),
 "vintage": ("90's vintage licht", "Astrodisco en Golden Scan", "vintage-lighting.html", "img/diensten/astrodisco-breed.jpg", "Clay Paky Astrodisco", ""),
 "muziek": ("Dj's en artiesten", "vocalist, saxofonist, percussionist", "artiesten.html", "img/jubileum-breed.jpg", "Tuinfeest met dj en saxofonist", ""),
 "djs": ("Dj's", "dj's en artiesten: vocalist, saxofonist, percussionist", "artiesten.html", "img/jubileum-breed.jpg", "Tuinfeest met dj en saxofonist", ""),
 "coffee": ("Coffee cuts", "playlists of een live dj voor je koffiebar of bar", "custom-dj-mix.html#coffee-cuts", "img/diensten/coffee-cuts.jpg", "Coffee cuts: glas koffie op een vinylplaat in de zon", "center 8%"),
 "playlists": ("Playlists", "coffee cuts en custom dj-mixes", "custom-dj-mix.html#coffee-cuts", "img/diensten/coffee-cuts.jpg", "Coffee cuts: glas koffie op een vinylplaat in de zon", "center 8%"),
 "communicatie": ("Communicatie\u00adadvies", "boodschap, speeches, uitnodigingen, video", "communicatieadvies.html", "img/diensten/communicatieadvies-tegel.jpg", "Maarten Versteeg", "center 8%"),
 "aankoop": ("Aankoop\u00adadvies", "licht en geluid, merkonafhankelijk, voor venues", "aankoopadvies.html", "img/diensten/aankoopadvies-meting.jpg", "Akoestische meting van een speaker in een meetkamer", ""),
 "advies": ("Advies", "communicatieadvies en aankoopadvies", "communicatieadvies.html", "img/diensten/communicatieadvies-tegel.jpg", "Maarten Versteeg", "center 8%"),
}
def tegel(k, groep=""):
    titel, sub, href, img, alt, pos = T[k]
    st = f' style="object-position:{pos}"' if pos else ""
    g = f' data-g="{groep}"' if groep else ""
    return (f'<a class="pt-tegel"{g} href="{href}"><img src="{img}" alt="{e(alt)}" loading="lazy"{st}>'
            f'<span class="pt-tekst"><span class="pt-titel"><span>{e(titel)}</span><i aria-hidden="true">→</i></span><span class="pt-sub">{e(sub)}</span></span></a>')

CSS = """<style>
.pt-proef{font:400 13px/1.4 var(--tekst);color:#a5a59e;margin:0 0 22px}.pt-proef a{color:inherit;text-underline-offset:3px}.pt-proef b{color:var(--wit);font-weight:500}
.pt-raster{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pt-tegel{display:grid;grid-template-rows:auto 1fr;background:#232423;border-radius:10px;overflow:hidden;color:var(--wit);text-decoration:none;min-width:0}
.pt-tegel img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;transition:transform .4s}
.pt-tegel:hover img{transform:scale(1.03)}
.pt-tegel:focus-visible{outline:2px solid var(--koraal);outline-offset:3px}
.pt-tekst{display:block;padding:14px 16px 16px}
.pt-titel{display:flex;justify-content:space-between;align-items:baseline;gap:10px;font:300 26px/1.1 var(--kop)}
.pt-titel i{font:400 18px/1 var(--tekst);flex:none}
.pt-titel span{min-width:0;hyphens:manual;overflow-wrap:break-word}
@media (min-width:901px){.pt-raster.n2 .pt-tegel img{aspect-ratio:2/1}}
.pt-sub{display:block;margin-top:5px;font:400 14px/1.4 var(--tekst);color:#c9c8c3}
.pt-tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;max-width:560px;margin:0 0 24px}
.pt-tabs.k4{grid-template-columns:repeat(4,minmax(0,1fr));max-width:720px}
@media (max-width:520px){.pt-tabs.k4{gap:6px}.pt-tabs.k4 .pl-tab{padding:12px 4px;font-size:10.5px;letter-spacing:.08em}}
.pt-tabs .pl-tab{text-align:center;padding:13px 8px}
.pt-raster [hidden]{display:none}
.pt-raster.n2{grid-template-columns:repeat(2,minmax(0,1fr))}.pt-raster.n4{grid-template-columns:repeat(4,minmax(0,1fr))}
@media (max-width:900px){.productlijst.pt{padding-bottom:clamp(44px,10vw,64px)}.pt-raster,.pt-raster.n2,.pt-raster.n4{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.pt-tegel img{aspect-ratio:4/3}.pt-tekst{padding:11px 12px 13px}.pt-titel{font-size:21px}.pt-titel i{font-size:15px}.pt-sub{font-size:12.5px;line-height:1.35}}
</style>"""

def proefregel(nu):
    namen = [("raster", "proef-producten-raster.html", "zes tegels"), ("tabs", "proef-producten-tabs.html", "drie schakelaars"), ("vier", "proef-producten-vier.html", "vier schakelaars"), ("live", "index.html#producten-kop", "huidige versie")]
    delen = [f"<b>{t}</b>" if k == nu else f'<a href="{h}">{t}</a>' for k, h, t in namen]
    return f'<p class="pt-proef">Proef: {" · ".join(delen)}</p>'

KOP = '<div class="pl-kop"><h2 class="strip-kop" id="producten-kop">Hoogwaardige producten en diensten</h2></div>'
raster = (f'<section class="productlijst pt" aria-labelledby="producten-kop">\n    {KOP}\n    {proefregel("raster")}\n'
          f'    <div class="pt-raster">{"".join(tegel(k) for k in ("geluid", "dj", "licht", "djs", "playlists", "advies"))}</div>\n  </section>')

def schakelaars(groepen, nu):
    knoppen = "".join(f'<button type="button" role="tab" class="pl-tab{" aan" if i == 0 else ""}" aria-selected="{"true" if i == 0 else "false"}" data-g="{g}" data-n="{len(ks)}">{naam}</button>' for i, (g, naam, ks) in enumerate(groepen))
    tegels = "".join(tegel(k, g) for g, _, ks in groepen for k in ks)
    return (f'<section class="productlijst pt" aria-labelledby="producten-kop">\n    {KOP}\n    {proefregel(nu)}\n'
            f'    <div class="pt-tabs k{len(groepen)}" role="tablist" aria-label="Soort aanbod">{knoppen}</div>\n    <div class="pt-raster">{tegels}</div>\n    {JS}\n  </section>')
JS = ("<script>(function(){var w=document.querySelector('.productlijst.pt'),t=[].slice.call(w.querySelectorAll('.pt-tabs .pl-tab')),r=w.querySelector('.pt-raster'),x=r.querySelectorAll('.pt-tegel');"
      "function kies(b){t.forEach(function(k){var a=k===b;k.classList.toggle('aan',a);k.setAttribute('aria-selected',a)});"
      "[].forEach.call(x,function(a){a.hidden=a.dataset.g!==b.dataset.g});r.className='pt-raster n'+b.dataset.n}"
      "t.forEach(function(k){k.addEventListener('click',function(){kies(k)})});kies(t[0])})();</script>")
tabs = schakelaars([("geluid", "Geluid", ("geluid", "dj")), ("licht", "Licht", ("sfeer", "dansvloer", "vintage")), ("diensten", "Diensten", ("muziek", "coffee", "communicatie", "aankoop"))], "tabs")
vier = schakelaars([("geluid", "Geluid", ("geluid", "dj")), ("licht", "Licht", ("sfeer", "dansvloer", "vintage")), ("muziek", "Muziek", ("muziek", "coffee")), ("advies", "Advies", ("communicatie", "aankoop"))], "vier")

def pagina(blok, naam, titel):
    t = s[:m.start()] + blok + s[m.end():]
    t = re.sub(r"<!--og-->.*?<!--/og-->", "", t, flags=re.S)
    t = re.sub(r'<link rel="canonical"[^>]*>', "", t)
    t = re.sub(r'<meta name="robots"[^>]*>', "", t)
    t = re.sub(r"<title>.*?</title>", f"<title>HEAR · proef: {titel}</title>", t, count=1, flags=re.S)
    t = t.replace("</head>", f'<meta name="robots" content="noindex,nofollow">{CSS}\n</head>', 1)
    (site / naam).write_text(t, encoding="utf-8")
    print("ok", naam)
pagina(raster, "proef-producten-raster.html", "producten als raster")
pagina(tabs, "proef-producten-tabs.html", "producten met drie schakelaars")
pagina(vier, "proef-producten-vier.html", "producten met vier schakelaars")
