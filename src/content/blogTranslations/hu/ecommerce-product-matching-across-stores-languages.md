---
title: "Ez ugyanaz a termék? Ajánlatok párosítása boltok és nyelvek között"
description: "Hogyan ismerd fel ugyanazt a terméket több webáruházban és nyelven: miért csapnak be a hasonló címek, mely mezőkben bízhatsz, és mikor kérdezz meg egy embert. Python-kóddal."
seoTitle: "Termékpárosítás boltok és nyelvek között"
downloads:
  - file: "ecommerce-product-matching-across-stores-languages/hu/product-matching-test.xlsx"
    label: "Excel-teszt, amely megtalálja a rossz árat mutató párosításokat"
---

A „Nora desk lamp 40 cm” és a „Nora desk lamp 60 cm” neve majdnem ugyanaz. Két különböző termék. A „Nora desk lamp 40 cm” és a „Schreibtischlampe Nora” nevében szinte semmi közös nincs. Ugyanaz a lámpa.

Ha boltok árait hasonlítod össze, ezen múlik, hogy megbízhatnak-e benned. Én az [Orgeliához](/hu/projects/orgelia/) dolgozom rajta, ahol a termékek több boltból, országból és nyelvből érkeznek.

## A hasonló cím rossz kiindulópont

Vettem hat kitalált párt, és megmértem, mennyire hasonlítanak a címeik. Az eredmény a fenti képen látszik, és rosszabb, mint ha haszontalan volna:

- A három **leghasonlóbb** pár mind különböző termék: más méret, négydarabos készlet, más márka.
- A három **legkevésbé hasonló** pár mind ugyanaz a termék, csak más nyelven.

Ezen egy jobb küszöbérték sem segít. Bárhol húzod meg a határt, előbb vonod össze a különböző méretű lámpákat, mint a németet és az angolt. A boltok embereknek írják a címeket, és egy ember azonnal észreveszi a „60 cm”-t. Egy hasonlósági pontszám két megváltozott karaktert lát.

## Bízz a mezőkben, ebben a sorrendben

**1. Ami nem térhet el.** Ha mindkét ajánlatban szerepel méret vagy darabszám, és nem egyeznek, állj meg. Nem ugyanazt veszed meg, akármennyire hasonlít a többi.

**2. A vonalkód.** Az EAN a legerősebb jel, amit kaphatsz, de előbb ellenőrizd. Az utolsó számjegyet a többi tizenkettőből számolják, ezért néhány sor kód megtalálja a legtöbb elgépelést:

```python
def valid_ean(code):
    if len(code) != 13 or not code.isdigit():
        return False
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(code[:12]))
    return (10 - total % 10) % 10 == int(code[12])
```

Még két csapda: ha egy vonalkód egy bolton belül több terméknél is szerepel, semmit sem bizonyít. Az `sku` nevű mező pedig általában a bolt saját száma. Egy másik boltban nem jelent semmit.

**3. A márka és a név.** Az azonos márka és a hasonló név jó ok arra, hogy közelebbről megnézd. Bizonyítéknak kevés.

## Adj a kódodnak egy harmadik választ

A legtöbb párosító kód igent vagy nemet tud mondani. A leghasznosabb változtatás, ha megengedsz egy harmadik választ: **kérdezz meg egy embert**.

```python
def decide(a, b):
    for field in ("size", "pack"):
        if a[field] and b[field] and a[field] != b[field]:
            return "különböző", f"{field} eltér"
    if valid_ean(a["ean"]) and valid_ean(b["ean"]):
        return ("azonos", "azonos érvényes EAN") if a["ean"] == b["ean"] else ("különböző", "eltérő EAN")
    if a["brand"] == b["brand"]:
        return "kérdezz embert", "azonos márka, de nincs EAN, ami bizonyítja"
    return "különböző", "eltérő márka"
```

A hat párból ez megtalálja azt a kettőt, amelyet vonalkód bizonyít, elutasítja a három rosszat, és egyet emberhez küld. Két különböző terméket sosem von össze.

Indokot is ad. Ha három hónap múlva valaki megkérdezi, miért szerepel együtt két ajánlat, az „azonos érvényes EAN” válasz. A 0,87-es pontszám nem az.

## Miért választom inkább a kihagyott párt

A két lehetséges hiba nem kerül ugyanannyiba.

Ha kihagysz egy párt, a látogató két külön terméket lát. Kár érte, de senkit sem vezet félre. Ha viszont két különböző terméket vonsz össze, azt állítod, hogy az egyik bolt sokkal olcsóbb, és ez nem igaz. Akkor derül ki, amikor megérkezik a kisebb lámpa.

Ezért magasra teszem a lécet az „azonos” válasznál, és elfogadom, hogy néhány valódi pár egy emberre vár.

## Nehéz párokkal tesztelj

Ha véletlenszerű termékekkel tesztelsz, szinte minden pár láthatóan különböző, és csodás lesz az eredményed. Gyűjts inkább hasonlító párokat: más méreteket, készleteket, fordításokat, egy betűben eltérő márkákat. Ötven ilyenből többet tanulsz, mint ötezer könnyűből.

Először egy ember döntsön, aki nem látja, mit mondott a kód. Aztán mindenekelőtt egy dolgot számolj meg: **a rendszered által összevont párok közül hány rossz?**

Az alábbi Excel-fájl ezt számolja. Beírod a döntéseket, és pirossal jelöl minden párt, amely rossz árat mutatna.

## Hol a helye a rendszeredben

Akkor párosíts, amikor az adatokat már megtisztítottad, de még nem mutattad meg, és sosem magában a weboldalban. Így egy szabályon az oldalak módosítása nélkül is javíthatsz. A többi lépésről [az adatfolyamatról szóló cikk](/blog/ecommerce-data-pipeline-scrape-normalize-enrich/) ír (angolul).

Vannak terméklistáid, amelyeknek össze kellene illeniük, de nem illenek? [Küldj két-három nehéz példát](/hu/contact/#project-request), és megírom, mivel próbálkoznék először.
