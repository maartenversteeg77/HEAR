#!/usr/bin/env python3
"""Proef (4 dec): kop van de productpagina's met een lage beeldband als navigatie-element.
Het keuzemenu ligt over het beeld (zelfde vorm als op de overzichtspagina) en het beeld laat zien wat het menu zegt;
het kader met de paginanaam uit de huidige kop vervalt, de kernzin blijft als ondertitel onder de band.
Maakt proefkopieën van drie echte pagina's: proef-beeld-<naam>.html. Niet gelinkt, noindex; de echte pagina's blijven ongewijzigd.
Draait achteraan in de build (na bouw-diensten en bouw-icoon)."""
import pathlib, re, sys, html
site = pathlib.Path(__file__).resolve().parent.parent / "site"
e = html.escape
# bron: (naam proef, beeld, alt, uitsnede, regel onder de titel)
PAGINAS = {
    "booth-dj-gear.html": ("dj-gear", "img/diensten/euphonia.jpg", "AlphaTheta Euphonia rotary mixer in rood licht", "center 34%", "CDJ-3000X, V10, Euphonia, WARM2 en booth"),
    "high-end-audio.html": ("geluid", "img/diensten/kx-serie-familie.jpg", "RCF KX-serie: drie topkasten naast elkaar", "center 62%", "RCF KX en Brooklyn Audio"),
    "custom-dj-mix.html": ("coffee-cuts", "img/diensten/coffee-cuts.jpg", "Coffee cuts: glas koffie op een vinylplaat in de zon", "center 88%", "playlists, dj-sets en remixes op maat"),
}
CSS = """<style>
.kb-band{position:relative;margin:22px 0 0}
.kb-band>img{display:block;width:100%;height:clamp(190px,19vw,280px);object-fit:cover;border-radius:12px}
.casehead h1.kb-kies{position:absolute;left:18px;top:18px;margin:0;width:min(480px,calc(100% - 36px));max-width:none;font:inherit}
.kb-kies .pk{display:block;position:relative}
.kb-knop{display:grid;grid-template-columns:1fr auto;align-items:center;gap:4px 16px;width:100%;text-align:left;cursor:pointer;background:rgba(25,26,25,.5);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border:1px solid rgba(246,245,241,.55);border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,.3);padding:14px 16px 14px 20px;color:var(--wit)}
.kb-knop:hover,.kb-knop[aria-expanded="true"]{border-color:var(--wit)}
.kb-knop:focus-visible{outline:2px solid var(--koraal);outline-offset:3px}
.kb-titel{font:300 34px/1.05 var(--kop)}
.kb-sub{grid-column:1;font:400 14px/1.4 var(--tekst);color:#e6e5e0}
.kb-knop i{grid-column:2;grid-row:1/3;width:44px;height:44px;border-radius:50%;background:var(--wit);position:relative}
.kb-knop i::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:10px;border-right:2px solid var(--zwart);border-bottom:2px solid var(--zwart);transform:translate(-50%,-70%) rotate(45deg);transition:transform .2s}
.kb-knop[aria-expanded="true"] i::after{transform:translate(-50%,-30%) rotate(-135deg)}
.kb-kies .pk-menu{left:0;right:0;min-width:0;top:calc(100% + 6px)}
@media (max-width:720px){.kb-band>img{height:180px}.casehead h1.kb-kies{left:12px;top:12px;width:calc(100% - 24px)}.kb-knop{padding:11px 12px 11px 15px}.kb-titel{font-size:27px}.kb-sub{font-size:13px}.kb-knop i{width:38px;height:38px}}
</style>"""
for bron, (naam, beeld, alt, pos, sub) in PAGINAS.items():
    s = (site / bron).read_text(encoding="utf-8")
    m = re.search(r'<section class="casehead">(.*?)</section>', s, re.S)
    if not m: sys.exit(f"NIET GEVONDEN: kop in {bron}")
    kop = m.group(1)
    kruimel = re.search(r'<a class="crumb".*?</a>', kop, re.S).group(0)
    veeg = re.search(r'<nav class="zijnav kk-veeg".*?</nav>', kop, re.S).group(0)
    titel = re.search(r'<button[^>]*class="pk-knop kk-knop"[^>]*><span class="pk-t">(.*?)</span>', kop, re.S).group(1)
    menu = re.search(r'<ul class="pk-menu".*?</ul>', kop, re.S).group(0)
    js = re.search(r'<script>.*?</script>', kop, re.S).group(0)
    kernzin = re.search(r'<p class="kk-sub">.*?</p>', kop, re.S).group(0)
    rest = kop[kop.index(kernzin) + len(kernzin):].replace(js, "")
    nieuw = (f'<section class="casehead">{kruimel}{veeg}'
             f'<div class="kb-band"><img src="{beeld}" alt="{e(alt)}" style="object-position:{pos}">'
             f'<h1 class="kb-kies"><span class="pk"><button type="button" class="pk-knop kb-knop" aria-expanded="false" aria-controls="pk-menu">'
             f'<span class="kb-titel">{titel}</span><small class="kb-sub">{e(sub)}</small><i aria-hidden="true"></i></button>{menu}</span></h1></div>'
             f'{kernzin}{rest}{js}</section>')
    t = s[:m.start()] + nieuw + s[m.end():]
    t = re.sub(r"<!--og-->.*?<!--/og-->", "", t, flags=re.S)
    t = re.sub(r'<link rel="canonical"[^>]*>', "", t)
    t = re.sub(r'<meta name="robots"[^>]*>', "", t)
    t = t.replace("</head>", f'<meta name="robots" content="noindex,nofollow">{CSS}\n</head>', 1)
    uit = f"proef-beeld-{naam}.html"
    (site / uit).write_text(t, encoding="utf-8")
    print("ok", uit)
