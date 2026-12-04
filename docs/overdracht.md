# HEAR-website: overdracht voor een nieuwe werkdraad

Bijgewerkt op 13 november 2026. Lees eerst dit document, daarna de laatste 60 regels van `docs/besluiten.md`. Dit document vervangt de versie van 18 oktober; die klopte op veel punten niet meer.

## 1. Wat het is

- Statische site (HTML en CSS, geen framework) voor HEAR: licht, geluid en muziek voor events, van Maarten Versteeg, Amsterdam.
- Live op **https://hear.nl**. Repo `maartenversteeg77/HEAR`, branch `main`. Elke push deployt automatisch via Cloudflare Workers Builds.
- Maarten kijkt op de live site, meestal op zijn iPhone, en geeft korte wijzigingen. Werkwijze: aanpassen, bouwen, lokaal controleren, committen, pushen, wachten tot de deploy klaar is, en dan in gewone taal melden wat er staat.

## 2. Controleer dit vóór je een antwoord of tekst stuurt

Dit zijn de correcties die Maarten het vaakst heeft moeten herhalen. Loop ze elke keer na.

1. **Zijn tekst letterlijk.** Alleen spelling en interpunctie corrigeren, en elke correctie benoemen. Goedgekeurde tekst blijft staan.
2. **Vraag of opdracht?** Bij een vraag ("Beter zo?", "Kan dit?") eerst antwoorden en niet meteen bouwen. Bij een opdracht direct uitvoeren, zonder "zal ik…?".
3. **Niet uitleggerig.** Geen element te zwaar maken. Een advertentie brengt sfeer over, geen redenering.
4. **Geen avondverloop beschrijven** (binnenkomst, opbouw, "dansbaar als het zover is"). Dat hoort gewoon zo.
5. **Propositie, geen ding.** Niet "een microfoon", wel "de mogelijkheid om versterkt een speech te geven".
6. **Geen onzin-poëzie.** Geen zinnen die mooi klinken maar niets zeggen, geen verzonnen tegenstellingen, geen aannames over de avond van de klant.
7. **Geen van…naar en van…tot, niet openen met wat je niet doet, geen metatekst.**
8. **Engels: niet vertalen maar opnieuw schrijven.** Schrijf de Engelse zin vanuit de betekenis en lees hem daarna los van het Nederlands na. Toets: zou een Engelstalige tekstschrijver het zo opschrijven? Dit ging meerdere keren mis.
9. **Feiten opzoeken**, niet uit het hoofd. Lukt dat niet, dan zeggen dat het niet is geverifieerd.
10. **Pas zeggen dat iets live staat als het gecontroleerd is.** Na een CSS-wijziging de berekende waarde in de browser controleren (zie 6).
11. **Antwoord in het Nederlands, kernpunt eerst, pro's en cons met zekerheidsmarge, één vraag per keer, niet pleasen.**

## 3. Vaste regels

- **Privé:** privé-mail en privénummer nooit publiceren. Publiek zijn alleen maarten@hear.nl en +31 6 24560220. De Resend-sleutel staat alleen in Cloudflare.
- **Beeld:** geen AI-beelden. Stockbeeld alleen als je het er niet aan afziet.
- **Prijzen:** maatwerk. Geen prijspagina in het menu. De enige prijs op de site is de richtprijs op de actiepagina nieuwjaarsborrel.
- **Huisstijl:** zwart `#191A19`, wit `#F6F5F1`, koraal `#D47763`, turquoise `#7AC3C9` als steunkleur. Maximaal twee kleuren per onderdeel. Koppen in Advent Pro Light, lopende tekst Helvetica.
- **Loggen:** elk besluit met datum in `docs/besluiten.md`.

## 4. Structuur van de site

Menu: **Cases · Voor wie we werken · Producten · Nieuws · Over HEAR**, plus de knop "Plan een gesprek" en de taalknop.

| Onderdeel | Bron |
|---|---|
| Homepage `site/index.html` | met de hand; het blok "Voor wie is HEAR" wordt door `bouw-doelgroepen.py` ingevoegd. Het blok "Hoogwaardige producten en diensten" (4 dec) staat er twee keer in: zes tegels voor desktop (`pt-breed`) en vier schakelaars met tegels voor schermen tot 900 px (`pt-smal`); wijzig je een tegel, doe dat op beide plekken. De opmaak staat onderaan `home.css`; de homepage laadt `home.css?v=…`, hoog dat nummer op als je de opmaak van de homepage wijzigt, anders zien terugkerende bezoekers de oude opmaak. Het oude blok staat in `archief/home-productlijst-tot-4dec.html` |
| Doelgroeppagina's (zakelijke-events, merken-en-bureaus, dance-events, bijzondere-eventlocaties) en `doelgroepen.html` | `scripts/bouw-doelgroepen.py` |
| Actiepagina `nieuwjaarsborrel.html` | `CAMPAGNE` in `scripts/bouw-doelgroepen.py` |
| Landingspagina `coffeecuts-trial.html` | `scripts/bouw-coffeecuts-trial.py` (na `bouw-doelgroepen`, vóór `bouw-og`: kop, voet en formulierscript komen uit `nieuwjaarsborrel.html`) |
| Cases | `scripts/bouw-cases.py` ← `site/cases.json` (volgorde van het bestand) |
| Producten en diensten | `scripts/bouw-diensten.py` ← `content/diensten.json` |
| Waarden | `scripts/bouw-principes.py` |
| Netwerkpartners | `scripts/bouw-partners.py` |
| Nieuws | `scripts/bouw-nieuws.py` ← `content/nieuws.json` |
| Engels `site/en/` | `scripts/bouw-en.py` ← `content/en.json` |
| Over HEAR `site/over-hear.html` | met de hand |
| 404-pagina's | `scripts/bouw-404.py` |
| Favicon-links | `scripts/bouw-icoon.py` |
| Sitemap en robots | `scripts/bouw-sitemap.py` (draait als laatste) |

**Koppen:** kleine koraal labels in hoofdletters (`strip-kop`, `lp-strip`), met op de landingspagina's soms een cursieve regel eronder (`lp-motto`). Regel: een werkwoord alleen waar je ergens heen gaat, een bijvoeglijk naamwoord alleen waar het iets zegt.

## 5. Bouwen en deployen

Volledige build, in deze volgorde:

```
for f in doelgroepen coffeecuts-trial cases diensten principes relevant privacy partners prijs mixes aanvraag nieuws en og 404 icoon sitemap proef-home; do python3 scripts/bouw-$f.py; done
python3 scripts/check-css.py
```

Onschuldige waarschuwingen van check-css: cc-, nieuws-rij, systeemadvies, v2- en vb-classes.

- **Engels:** `content/en.json` bevat paren Nederlands → Engels per pagina. `bouw-en.py` stopt met "NIET VERTAALD" als de Nederlandse helft van een paar niet meer op de pagina staat. Wijzig je Nederlandse tekst, werk dan het paar bij.
- **Alleen-Nederlands op de homepage:** `bouw-en.py` haalt de campagnestrook (`nj-strip`) uit de Engelse homepage.
- **Statische pagina's** (zoals prive-event, radio-mixes, merken) hebben een eigen kopie van het menu. Een menuwijziging moet dus ook daar worden doorgevoerd.
- **Commit:** met `git -c user.name="Maarten Versteeg" -c user.email="maartenversteeg77@users.noreply.github.com"`, een korte Nederlandse omschrijving en de attributieregels die de sessie opgeeft. Daarna pushen en de deploy volgen met `gh api repos/maartenversteeg77/HEAR/commits/<sha>/check-runs`.
- **Begin van een draad:** eerst `git pull --rebase origin main`. Er kan vanuit een andere draad gepusht zijn.

## 6. Controleren

- **Lokaal:** `python3 -m http.server 8811` in `site/`, en Playwright met het iPhone 13-profiel en met een desktopvenster van 1440 breed.
- **hear.nl is vanuit de werkomgeving niet te openen** (de proxy geeft 403). Live controleren kan dus niet; zeg dat erbij.
- **Valkuil in de CSS:** op de homepage laadt `doelgroep.css` ná `home.css`. Een regel in `home.css` kan daardoor stil worden overschreven. Controleer na een CSS-wijziging de berekende waarde in de browser.
- **iPhone:** echte Safari wijkt soms af van de simulatie, bijvoorbeeld bij datumvelden. Vraag Maarten om te kijken als het om formuliervelden gaat.

## 7. Actiepagina nieuwjaarsborrel (campagne tot en met januari 2027)

- Adres: hear.nl/nieuwjaarsborrel. Niet in het menu, niet in de sitemap, niet in Google, alleen Nederlands.
- Opbouw: titel op twee regels ("Heb jij al een nieuwjaarsborrel gepland?" en "Wij helpen je graag!"), beeld met het turquoise label "Nog enkele data in januari vrij" en de knop "Vraag vrijblijvend een offerte aan", korte intro, vier punten aanbod, richtprijs, formulier met datum en aantal gasten. Onder het formulier staat één klikbare tegel "Voor wie we werken" (naar het doelgroepenoverzicht, met het beeld van de eventmanagers-tegel) en daaronder alleen een juridische regel.
- Prijs: "Vanaf € 10 per gast, met een minimum van € 1.500", vanaf 500 gasten op aanvraag. Geen aantal uren, geen kortingsactie.
- Titels: het tabblad heeft "Licht, geluid en muziek voor jouw nieuwjaarsborrel | HEAR"; de deeltitel (`og:title`) is apart ingesteld op "Wij helpen je graag", omdat Facebook die in de advertentie links van de knop toont en na ongeveer 33 tekens afbreekt. Een afwijkende deeltitel stel je in met `<meta name="deeltitel">`; `bouw-og.py` neemt die over.
- Meten: de Meta-advertenties krijgen utm-parameters (`utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign=nieuwjaarsborrel_2027&utm_term={{adset.name}}&utm_content={{ad.name}}`; `utm_term` is de advertentieset, dus de doelgroep). De pagina zet die in een verborgen formulierveld `utm`, en de mail sluit af met "Pagina: …" en "Herkomst: …". Geen statistiekprogramma, geen pixel, geen cookies.
- Op de homepage staat een turquoise strook naar deze pagina, tussen "Voor wie is HEAR" en "Bekijk de cases". **Na januari weghalen.**
- LinkedIn toont bij gewone posts met een link alleen een kleine tegel. Daarom plaatst Maarten een los beeld met de link in de tekst. De advertentie die hij op 13 november plaatste, heeft hij zelf gemaakt; zie hoofdstuk 8.
- De advertentie zegt "Vraag vrijblijvend een voorstel aan", de actiepagina zegt nog "offerte". Niet gelijkgetrokken; aan Maarten voorleggen.

## 8. Advertenties: wat Maartens eigen versie leert

Mijn versies van het LinkedIn-beeld pakten hem niet. Zijn eindversie (13 november): de foto over het hele vlak, de kop "Breng je nieuwjaarsborrel *tot leven*.", daaronder "Met een DJ, licht, geluid en aankleding.", klein "Nog enkele data in januari vrij", een turquoise knop "Vraag vrijblijvend een voorstel aan" en het adres. Wat daaruit volgt voor een volgende advertentie:

1. **Een advertentie is geen pagina.** Ik nam de opbouw van de webpagina over: zwarte balk, foto, voetregel. Hij liet de foto het hele vlak vullen en zette de tekst erop. Begin bij het beeld, niet bij de paginaopbouw.
2. **Kop is een belofte, de regel eronder zegt wat je levert.** "Breng … tot leven" belooft iets, en "Met een DJ, licht, geluid en aankleding" maakt het meteen concreet. Ik zette wat HEAR doet in een kleine voetregel, los van de kop. Belofte en bewijs horen direct onder elkaar.
3. **Begin bij het merkprincipe.** Zijn kop is de transformatie uit de huisstijl. Ik noemde die richting wel ("Maak van je nieuwjaarsborrel een event"), maar zette in op een woordspeling en een rolverdeling. Werk bij een kop eerst het merkprincipe uit, en pas daarna andere vormen.
4. **Eén accent.** Bij hem is alleen de knop gekleurd en staat de schaarste er klein boven. Ik gaf de schaarste een groot turquoise label en zette ook de voetregel in turquoise, waardoor twee dingen om aandacht vroegen. Dit is dezelfde correctie als "niet één element te zwaar maken".
5. **Een knop in het beeld mag.** Ik liet hem weg omdat je er niet op kunt tikken. Dat was te letterlijk gedacht: in een advertentie is de knopvorm een afspraak die zegt wat je moet doen. De knoptekst komt terug in de tekst van de post, met de link.
6. **Gewone woorden.** "Voorstel" in plaats van "offerte", "aankleding" in plaats van "truss en decoraties".
7. **Zijn regels gelden per soort tekst.** In de posttekst schrijft hij zelf "Van openingsspeech tot de laatste dans". De regel tegen van…tot geldt voor de teksten op de site; leg hem niet ongevraagd op aan zijn advertentieteksten.

## 9. Open punten

- "Offerte" of "voorstel" op de actiepagina (de advertentie zegt "voorstel").
- Meta-pixel: gebouwd en getest op 14 november (cookiemelding met Akkoord / Liever niet, gebeurtenis Lead bij een aanvraag, privacyverklaring aangepast), maar op verzoek van Maarten weer uitgezet. De site zet dus geen cookies. Terugzetten: de commit "f98ffdf" opnieuw toepassen (`git revert` van de terugdraai-commit). Pixel-ID 1122856917017005, gegevensset "pixel-nieuwjaarsborrel". Nodig als hij wil sturen op weergaven van de landingspagina. Op 14 november nogmaals aangezet en dezelfde nacht definitief weggehaald: geen pixel, geen cookiemelding. Daardoor kan Meta niet sturen op 'weergaven van landingspagina'; het prestatiedoel is 'klikken op links'. Terugzetten kan met een revert van de commit die hem weghaalde.
- Meta-campagne nieuwjaarsborrel loopt sinds 14 november als eerste oefening: één advertentieset, brede selectie op functies, klein budget. Na afloop: resultaten bekijken (aanvraagmails met "Herkomst", uitsplitsing in Advertentiebeheer of een CSV-export) en dan een betrouwbare koppeling tussen Meta en Claude kiezen, zodat Claude campagnes kan bouwen en Maarten ze per opdracht aanstuurt. Kandidaten uit de connectorlijst, nog niet beoordeeld: Adspirer Social Ads, Windsor.ai for Paid Media, Supermetrics.
- Voettekst: de juridische regel (`.voet-klein`) staat onder de kolommen op één regel met | ertussen; onder 1180px onder elkaar. Een deel van de pagina's neemt de voettekst over uit `index.html`, maar zo'n 38 pagina's (cases, doelgroepen, diensten, over-hear en hun Engelse versies) hebben hem vast in het bestand staan. Wijzig je de voettekst, controleer dan met `grep -rL` of alle 81 pagina's de nieuwe versie hebben.
- **Blokjes als beeld voor 'zelf samenstellen'** (20 nov, door Maarten bewaard als idee voor de huisstijl): eigen tekening van een blokje, schuin van boven met ronde noppen, in de huiskleuren; wit = niet gekozen, kleur = gekozen; een stapel die groeit met elke keuze. Staat in de Conscious-demo (`iso_stapel` in `scripts/bouw-conscious.py`). Geen puzzelvormen, geen foto in blokjes, het woord LEGO nergens. Volledige beschrijving in `docs/besluiten.md` onder 20 nov.
- Aanvraagformulier (20 nov): Maarten houdt het bestaande formulier in drie stappen. De proef met twee ingangen en blokjes (`/proef-aanvraag`) is weggehaald; de blokjes blijven alleen op de Conscious-pagina. De lijst in stap 3 (`DIENSTEN` in `scripts/bouw-aanvraag.py`) is aangevuld met decoratie, 90's vintage licht, ledschermen met VJ en geuren-dj.
- Demo Conscious Hotels / Hotel V (20 nov): `/conscious-met-prijzen` en `/conscious-zonder-prijzen`, gebouwd door `scripts/bouw-conscious.py` (na `bouw-doelgroepen`, want kop en voet komen uit `nieuwjaarsborrel.html`). Bouwstenen met prijzen staan bovenin het script. Maarten kiest een variant; die komt dan op `/conscious` en de andere gaat weg. Open: commissie van 10% in de prijs of niet, prijzen inclusief btw voor particulieren, transport en opbouw, definitieve foto.
- Proef 'home als vertrekpunt' staat op `/proef-home` (15 nov): vast scherm zonder scrollen, alleen de koraal knop rechtsboven, onder de hero vijf links (teksten = koppen van de strips) naar proefkopieën van de bestaande pagina's (`proef-doelgroepen`, `proef-cases`, `proef-diensten`, `proef-nieuws`, `proef-over-hear`). In die kopieën is het menu vervangen door een vaste balk 'Terug naar home'. Geen link naar de nieuwjaarsborrel. `python3 scripts/bouw-proef-home.py` draait als laatste in de build, anders lopen de kopieën achter. Niet gelinkt, noindex, alleen Nederlands. Wacht op Maartens oordeel; daarna doorvoeren of opruimen.
- Scherper origineel van de borrelfoto (het huidige bestand is 1533 pixels breed).
- Een quote van een klant of klantlogo's op de actiepagina, zonder link.
- Artikel "Wanneer licht het geluid versterkt": Maarten schrijft de eerste versie zelf. Opzet en bronnen staan in het projectdocument `claude/artikel-licht-versterkt-geluid.md`. Als hij een versie indient: beoordelen, en zijn tekst met de patronen opslaan in een projectdocument "Content structuur en tone of voice".
- Nieuwe tekst voor Over HEAR komt van Maarten zelf.
- Contrast van de kleine koraal labels op een lichte achtergrond.
- Lege linkerkolom bij "De momenten die het verschil maken" op de pagina voor merken.
- Toestemming van mensen op foto's; een groter origineel van de dansers op het tuinfeest.
- Opruimen: `site/v2.html` en `site/voorbeeld-producten.html` (proefpagina's, niet gelinkt).
- Search Console: de lijst met niet-geïndexeerde adressen opnieuw bekijken zodra Google de sitemap heeft verwerkt.
- Bouwvolgorde (20 nov): altijd de volledige build draaien, nooit alleen `bouw-en.py`: die zet de Engelse pagina's en nieuws terug zonder deelgegevens. Volgorde: doelgroepen coffeecuts-trial cases diensten principes relevant privacy partners prijs mixes aanvraag nieuws en og 404 icoon sitemap proef-home (og en icoon draaien twee keer: de sitemap heeft de deelgegevens van de Engelse pagina's nodig, en de Conscious-pagina's krijgen hun deelgegevens en icoon pas in de tweede ronde).
- **Samensteller (20 nov, vervangt de Conscious-demo):** de pagina is algemeen gemaakt en staat op `/samenstellen` (met prijzen) en `/samenstellen-zonder-prijzen`. Nergens meer een hotelnaam; de locatie is een vrij invulveld 'naam locatie'. Script `scripts/bouw-samenstellen.py`, opmaak `site/samenstellen.css`. De oude adressen `/conscious…` sturen in de worker door. Noindex, niet gelinkt. Wat hierboven over de Conscious-demo staat, geldt voor deze pagina. Open: welke variant blijft; de prijzen zijn gekozen voor zalen tot ongeveer 100 gasten en staan nu op een pagina voor elke locatie en elk aantal gasten.
- 20 nov: samensteller, prijs schaalt mee (Maarten: 'Ik wil het zo proberen'). In de zin bovenaan: grootte als keuzelijst (intiem tot 200, midsize 200 tot 500, groot 500 tot 1.000 gasten; vervangt het vrije aantal), plus uren dagprogramma en uren dj. Geluid voor muziek € 750 / € 1.000 / € 1.250 per grootte (Maarten); spraak (650/900/1.150) en muziek en spraak (850/1.100/1.350) houden hun verschil van € 100 (aanname van Claude, nog te bevestigen). Personeel is geen losse keuze meer: geluidstechnicus € 100 per uur dagprogramma, dj € 150 per uur; de tegels kleuren als er uren gekozen zijn. Ledscherm staat nu bij Licht en aankleding. Mail: velden 'Uren dagprogramma' en 'Uren dj' toegevoegd in de worker; 'Aantal gasten' bevat nu de grootte. Open: optie boven 1.000 gasten (alles uitgrijzen, voorstel op maat), licht dat niet meeschaalt, btw.
- 20 nov: samensteller, geluid versimpeld naar twee keuzes (Maarten): 'Geluid voor spraak' € 600 / € 900 / € 1.200 en 'Geluid voor spraak en muziek' ('Met microfoons, dj-booth en dj-gear') € 800 / € 1.100 / € 1.400 voor intiem / midsize / groot. 'Geluid voor muziek' is weg. Dit vervangt de bedragen van eerder vandaag (750/1.000/1.250 en de aanname van Claude voor de andere twee).
- 20 nov: samensteller, eigen groep 'Ledscherm' onderaan (Maarten: twee opties): 'Ledscherm voor presentaties' vanaf € 150 en 'Ledschermen voor VJ-dansvloereffecten' vanaf € 600; 'Ledscherm met logo' (op aanvraag) staat er als derde bij. Het losse 'Ledscherm' bij Licht en aankleding is weg. Worker: 'scherm' kan meerdere waarden hebben.
- **Samensteller weggehaald (20 nov, avond):** Maarten laat vaste prijzen per onderdeel los; het is te veel maatwerk. Beide pagina's zijn van de site. Het ontwerp met de blokjes is bewaard in `archief/samensteller/` (LEESMIJ, tekening, script, css, twee voorbeeldpagina's). Oude adressen (`/samenstellen…`, `/conscious…`) sturen door naar `/aanvraag`. Zijn werkwijze: eerst grootte en budget van de klant, dan een voorstel binnen budget plus een plusvoorstel. De bouwvolgorde is weer zonder 'samenstellen' en zonder tweede ronde og/icoon. Wat hierboven over de samensteller en de Conscious-demo staat, is daarmee geschiedenis.
- **Aanvraagformulier, nieuwe opbouw (20 nov, avond):** vier stappen (je event, je programma met poortvragen, budget en vrij veld, hoe verder: vrijblijvend voorstel of call, met contactgegevens) en een afsluitscherm per route. Alles staat in `scripts/bouw-aanvraag.py` (`PROGRAMMA`, `COMMUNICATIE`, `route`, `dank`); de worker kent de velden `route` en `programma`. De knop heet overal 'Vertel over je event'. Volledige beschrijving in `docs/besluiten.md` onder 20 nov. Open: echte test op hear.nl of de mail goed binnenkomt bij beide routes; de menuregel 'Voor een vrijblijvend voorstel of een call' is van Claude.
- **Aanvraagformulier, stand 21 nov:** vijf stappen: je event, je programma (poortvragen; gedeelde keuzes lopen gelijk en tonen 'reeds gekozen'; 'Inspiratie' als openklapblok; onderaan 'Ik weet nog niet wat ik nodig heb…'), budget (telt pas na aanraken) en toelichting, hoe verder (voorstel of call) met gegevens, en 'Controleer je aanvraag' met 'Wijzig' per onderdeel. Afsluitscherm per route zonder intro. De mail heeft een opgemaakte versie (functie `opgemaakt` in `src/index.js`), gevoed door het veld `overzicht`. **Controleer na elke wijziging dat veldnamen en waarden in NL en EN gelijk zijn**: een attribuutpaar in `A()` vervangt ook een gelijke veldnaam (zo werd `gasten` in het Engels `guests`). Alle stappen staan in `docs/besluiten.md` onder 20 en 21 nov.
- Landingspagina Coffee cuts trial (23 nov): hear.nl/coffeecuts-trial, voor een advertentie op LinkedIn. Een zaak (horeca of winkel) bestelt gratis één Coffee cuts- of Cocktail cuts-playlist. Niet in het menu, niet in de sitemap, noindex, alleen Nederlands. Formulier: playlist (Coffee cuts / Cocktail cuts), naam van de zaak, soort zaak, capaciteit, sfeer, link naar een playlist met 10 favoriete nummers (niet verplicht), Spotify of Tidal, naam, e-mail, telefoon. De worker kent de velden `cc_soort`, `cc_zaak`, `cc_capaciteit`, `cc_dienst`, `cc_playlist`; de mail sluit af met Pagina en Herkomst (utm), net als de nieuwjaarsborrel. Teksten, de lijst soorten zaken, 'voor overdag / voor de avond' en Spotify/Tidal zijn een eerste opzet van Claude, nog te bevestigen door Maarten. Niet ingevuld omdat onbekend: lengte van de playlist, levertijd, wat er na de gratis playlist komt.
