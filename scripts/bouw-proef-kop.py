#!/usr/bin/env python3
"""Proef (4 dec): kop van de productpagina's met de paginanaam als grote titel in een kader met pijltje (dat is het keuzemenu)
en de kernzin als ondertitel eronder. Geen losse knop rechtsboven en geen zichtbare pijlen meer.
Maakt proefkopieën van drie echte pagina's (korte, lange en middellange naam): proef-kop-<naam>.html.
Niet gelinkt, noindex; de echte pagina's blijven ongewijzigd. Draait na bouw-diensten en bouw-icoon (dus achteraan in de build)."""
import pathlib, re, sys
site = pathlib.Path(__file__).resolve().parent.parent / "site"
PAGINAS = {"high-end-audio.html": "geluid", "custom-dj-mix.html": "coffee-cuts", "communicatieadvies.html": "communicatieadvies"}
CSS = """<style>
.kk{margin:22px 0 0;font:inherit}
.kk .pk{position:relative;display:inline-block;max-width:100%}
.kk .kk-knop{display:inline-flex;align-items:center;gap:.55em;max-width:100%;background:none;border:1px solid #6b6b66;border-radius:14px;padding:.2em .5em .26em .42em;font:300 clamp(34px,4.4vw,64px)/1.06 var(--kop);letter-spacing:0;text-transform:none;text-align:left;color:var(--wit);cursor:pointer}
.kk .kk-knop:hover,.kk .kk-knop[aria-expanded="true"]{border-color:var(--wit)}
.kk .kk-knop i{flex:none;width:.26em;height:.26em;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translateY(-.12em);transition:transform .2s}
.kk .kk-knop[aria-expanded="true"] i{transform:rotate(-135deg) translateY(-.06em)}
.kk .pk-menu{left:0;right:auto;top:calc(100% + 8px);min-width:min(330px,calc(100vw - 2 * var(--rand)))}
.kk .pk-menu a{display:block;padding:7px 18px;font:300 22px/1.15 var(--kop);color:var(--wit);text-decoration:none}
.kk .pk-menu a:hover,.kk .pk-menu a[aria-current]{color:var(--koraal)}
.kk-sub{font:300 clamp(20px,2.1vw,30px)/1.25 var(--kop);margin:20px 0 0;max-width:58ch;text-wrap:balance;color:rgba(246,245,241,.92)}
.casehead .zijnav.kk-veeg{display:none}
</style>"""
for bron, naam in PAGINAS.items():
    s = (site / bron).read_text(encoding="utf-8")
    m = re.search(r'<section class="casehead">(.*?)</section>', s, re.S)
    if not m: sys.exit(f"NIET GEVONDEN: kop in {bron}")
    kop = m.group(1)
    titel = re.search(r'<span class="huidig">(.*?)</span>', kop).group(1)
    menu = re.search(r'<ul class="pk-menu".*?</ul>', kop, re.S).group(0)
    js = re.search(r'<script>.*?</script>', kop, re.S).group(0)
    pijlen = "".join(re.findall(r'<a class="pijl".*?</a>', kop, re.S))
    kernzin = re.search(r'<h1 class="kernzin">(.*?)</h1>', kop, re.S).group(1)
    rest = kop[kop.index("</h1>") + 5:]
    nieuw = ('<section class="casehead"><a class="crumb" href="diensten.html"><span class="sectie">Producten</span></a>'
             f'<nav class="zijnav kk-veeg" aria-hidden="true">{pijlen}</nav>'
             f'<h1 class="kk"><span class="pk"><button type="button" class="pk-knop kk-knop" aria-expanded="false" aria-controls="pk-menu"><span>{titel}</span><i aria-hidden="true"></i></button>{menu}</span></h1>'
             f'<p class="kk-sub">{kernzin}</p>{rest}{js}</section>')
    t = s[:m.start()] + nieuw + s[m.end():]
    t = re.sub(r"<!--og-->.*?<!--/og-->", "", t, flags=re.S)
    t = re.sub(r'<link rel="canonical"[^>]*>', "", t)
    t = re.sub(r'<meta name="robots"[^>]*>', "", t)
    t = t.replace("</head>", f'<meta name="robots" content="noindex,nofollow">{CSS}\n</head>', 1)
    uit = f"proef-kop-{naam}.html"
    (site / uit).write_text(t, encoding="utf-8")
    print("ok", uit)
