---
title: "PDF-feldolgozás Pythonban: egy halom PDF-ből megbízható adat"
description: "Hogyan dolgozz fel PDF-eket Pythonban: oldalanként szöveg vagy OCR, mezők kinyerése, az összegek ellenőrzése, és a kétes dokumentumok átadása egy embernek."
seoTitle: "PDF-feldolgozás Pythonban, lépésről lépésre"
downloads:
  - file: "pdf-document-processing-python-pipeline/example-invoices.pdf"
    label: "A példa-PDF a három számlával (angolul)"
---

Szöveget kinyerni egy PDF-ből három sor Python. Olyan adatot kapni, amelyet ránézés nélkül beírhatsz a könyvelésbe, egészen más feladat.

A különbség az, hogy mi történik, ha valami nem stimmel: egy oldal szkennelt, két számjegy felcserélődött, egy beszállító megváltoztatta az elrendezést. Ez a cikk megmutatja, hogyan építeném fel, egy kis futtatható példával.

## A példa: egy fájl, három számla

A notebook készít egy háromoldalas PDF-et, és elolvassa. Ez jön ki belőle:

| Oldal | Mi ez | Mit csinál a program |
| ---: | --- | --- |
| 1 | Számla szöveggel | Elfogadja: 120.00 + 80.50 az 200.50 |
| 2 | Ugyanolyan számla, képként | Nem talál szöveget, és OCR-re küldi az oldalt |
| 3 | Számla hibás végösszeggel | Tökéletesen kiolvassa a 354.00-t, és megáll, mert a sorok összege 345.00 |

A 3. oldal a fontos. A program nem hibázott az olvasásban. Egy jobb modell sem segített volna. Csak az ellenőrzés találta meg.

## 1. lépés: Oldalanként dönts, ne fájlonként

Egy PDF-ben lehet szöveg, szövegről készült kép, vagy mindkettő. Ha valaki egy szkennelt oldalt tett egy digitális szerződésbe, akkor az egész fájlra hozott döntés az egyik részére rossz lesz.

```python
def needs_ocr(page):
    return len(page.get_text().strip()) < 20 and bool(page.get_images())
```

Ahol van szöveg, azt olvasd. Gyorsabb az OCR-nél, és nem keveri össze az 1-est a 7-essel. OCR-t csak ott használj, ahol muszáj. A 20 karakteres határ kiindulópont, próbáld ki a saját fájljaidon. Egyes szkennerek hibákkal teli, rejtett szövegréteget is hozzáadnak, ezekből nézz meg párat kézzel.

A példa a [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/recipes-text.html) csomagot használja. Nézd meg a licencét, mielőtt kereskedelmi termékbe teszed. Szöveg olvasására a [pypdf](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) is megfelel.

## 2. lépés: Kezdd egyszerű szabályokkal

Ha tudod, mit keresel, gyakran nem kell nyelvi modell:

```python
total = re.search(r"Total\s+CHF ([\d.]+)", text)
```

Egy ilyen szabály nem kerül semmibe, mindig ugyanazt az eredményt adja, és látod, miért nem sikerült. Jól működik, ha a dokumentumok hasonlítanak egymásra.

Ha minden beszállító más elrendezést használ, vagy az információ egy mondatban bújik meg, akkor a modell a jobb eszköz. Használhatod mindkettőt: szabályokat annak a tíz beszállítónak, amelyik a legtöbb számlát küldi, modellt a többihez. Ami utána jön, ugyanaz marad.

## 3. lépés: Úgy ellenőrizz minden értéket, mintha egy idegen gépelte volna be

Ettől a lépéstől lesz a kinyert szövegből megbízható adat. A jó ellenőrzés olyasmire épül, ami kétszer is szerepel a dokumentumban:

- A sorok kiadják a végösszeget?
- Az áfa a megfelelő százaléka az összegnek?
- A fizetési határidő a számla dátuma után van?
- Stimmel az IBAN ellenőrző száma?
- Ismerjük ezt a beszállítót, és új ez a számlaszám?

Ehhez nem kell MI. És ugyanúgy működik, akár szabályból, akár OCR-ből, akár modellből jön az érték.

## 4. lépés: Jegyezd meg, honnan származik minden érték

Minden érték mellé tárold az oldalszámot és a szövegrészletet. Ha valaki megkérdezi, „honnan jött ez a 354.00?”, másodpercek alatt kapjon választ, ne egy 40 oldalas fájlt kelljen átnéznie.

Ettől az 5. lépés is sokkal gyorsabb lesz.

## 5. lépés: A kéteseket add oda egy embernek, és könnyítsd meg a dolgát

Egyetlen eszköz sem olvas el mindent helyesen. A kérdés az, hogy szól-e, amikor nem sikerült.

Mutasd meg az embernek az értéket, az okot („a sorok összege 345.00”) és a helyét az oldalon. Kijavít egy számot, és megy tovább. Ne kelljen újra elolvasnia az egész dokumentumot, mert akkor semmit sem spóroltál.

Ezeket a javításokat őrizd meg. Ennél jobb tesztadatot sosem kapsz.

## 6. lépés: Figyeld, mi változik

Hetente számold meg, hány oldal ment OCR-re, hány dokumentum bukott el egy ellenőrzésen, és hány került emberhez. Ha valamelyik szám megugrik, valószínűleg egy beszállító megváltoztatta a számláját. Ezt a számaidból szeretnéd megtudni, nem a könyvelődtől.

Arról, hogyan méred, hogy helyesek-e az értékek, [egy külön cikk szól, Excel-kiértékeléssel](/hu/blog/evaluate-pdf-extraction-accuracy-python/).

## És hol a helye egy chatbotnak?

Ha olyan kérdéseket tennének fel, mint „mely szerződések járnak le jövőre?”, akkor segít a nyelvi modellel támogatott keresés, erről [a LlamaIndexről szóló cikkben](/blog/llamaindex-for-pdf-processing/) írok (angolul). Azoknál az értékeknél, amelyek egy másik rendszerbe kerülnek, maradnék a fenti lépéseknél. Egy számot le lehet tesztelni. Egy bekezdést nehezebb.

## Kezdd egyetlen dokumentumtípussal

Vedd azt a dokumentumot, amely a legtöbb időt viszi el a csapatodtól. Gyűjts belőle húszat, írd fel az öt értéket, amelyre szükséged van, és tegyél mellé egy ellenőrzést. Ez egy kis projekt, és gyorsan megmutatja, érdemes-e folytatni.

Készítettem már éles használatra PDF-feldolgozást üzleti dokumentumokhoz, erről [a projekt oldalán](/hu/projects/pdf-processing-platform/) olvashatsz. Ha a cégednél valaki kézzel másol számokat PDF-ekből, [írd meg, melyik dokumentumról van szó](/hu/contact/#project-request).
