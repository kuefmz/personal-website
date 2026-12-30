---
title: "SHACL Pythonban: találd meg a hibás RDF-adatot a felhasználóid előtt"
description: "SHACL-útmutató Pythonban, pySHACL-lel: írj egy shape-et, ellenőrizd az RDF-adatokat, olvasd el a jelentést, és kerüld el a csapdát, amelyben a hibás adat ellenőrizetlenül átcsúszik."
seoTitle: "SHACL-ellenőrzés Pythonban: útmutató"
downloads:
  - file: "shacl-validation-python-rdf-data/shapes.ttl"
    label: "A cikkben szereplő SHACL-shape"
  - file: "shacl-validation-python-rdf-data/data.ttl"
    label: "A példaadat a rejtett hibával"
---

RDF-ben szinte bármit le lehet írni. Ez az erőssége, és ezért kerülhet a gráfodba figyelmeztetés nélkül egy termék ár nélkül, vagy olyan árral, amely valójában szöveg. Akkor veszed észre, amikor elromlik egy alkalmazás.

A SHACL a W3C szabványa ennek az ellenőrzésére. Leírod, hogyan néz ki egy jó rekord, és egy ellenőrző program felsorolja, ami nem illik rá. Pythonban ez körülbelül húsz sor.

A végén mutatok egy hibás rekordot, amely minden üzenet nélkül átmegy. Ha csak egy részt olvasol el, [az legyen](#a-csapda-adat-amelyet-senki-sem-ellenőriz).

## Mit ellenőrzünk

A kis katalógusunkban minden terméknek kell:

- pontosan egy SKU, amely szöveg;
- pontosan egy ár, amely tizedes szám, és nem negatív;
- pontosan egy márka, amelyet a gráf ismer.

SHACL-shape-ként leírva ez így néz ki. Mentsd el `shapes.ttl` néven.

```turtle
@prefix ex: <https://example.org/catalog/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

ex:ProductShape a sh:NodeShape ;
    sh:targetClass ex:Product ;
    sh:property [
        sh:path ex:sku ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:datatype xsd:string ;
        sh:minLength 1
    ] ;
    sh:property [
        sh:path ex:price ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:datatype xsd:decimal ;
        sh:minInclusive 0
    ] ;
    sh:property [
        sh:path ex:brand ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:nodeKind sh:IRI ;
        sh:class ex:Brand
    ] .
```

Olvasd felülről. Az `sh:targetClass` megmondja, kit ellenőrzünk: mindent, aminek a típusa `ex:Product`. Utána minden tulajdonsághoz jön egy blokk. Az `sh:minCount 1` azt jelenti, hogy kötelező, az `sh:maxCount 1` azt, hogy nem szerepelhet kétszer, az `sh:datatype` pedig azt, milyen típusú az érték.

Egy valódi boltban az ár egy ajánlathoz tartozna, pénznemmel és dátummal. Termékenként egy ár azért van, hogy rövid maradjon a példa.

## Egy hiba, amit nem látsz

Mentsd el ezt `data.ttl` néven. Jónak látszik, pedig hibás:

```turtle
@prefix ex: <https://example.org/catalog/> .

ex:brand-7 a ex:Brand .
ex:product-42 a ex:Product ;
    ex:sku "SKU-42" ;
    ex:price "12.50" ;
    ex:brand ex:brand-7 .
```

Az ár idézőjelben áll. Az RDF számára a `"12.50"` szöveg, a `12.50` pedig szám. Az elsővel nem tudsz számolni, és egy lekérdezés, amely a 20 frank alatti termékeket keresi, átsiklhat felette.

## Futtasd az ellenőrzést

Telepítsd a két csomagot: `python -m pip install pyshacl rdflib`. Mentsd el a programot `validate_catalog.py` néven ugyanabba a mappába, és indítsd el.

```python
from pathlib import Path
from rdflib import Graph, Literal, Namespace
from rdflib.namespace import XSD
from pyshacl import validate

EX = Namespace("https://example.org/catalog/")
data = Graph().parse("data.ttl", format="turtle")
shapes = Graph().parse("shapes.ttl", format="turtle")


def check(graph):
    return validate(
        graph,
        shacl_graph=shapes,
        inference="none",
        meta_shacl=True,
        advanced=False,
        js=False,
    )


conforms, report, text = check(data)
assert not conforms
Path("validation-report.ttl").write_text(
    report.serialize(format="turtle"), encoding="utf-8"
)
print(text)

# Demonstration repair after checking the source field's meaning.
data.remove((EX["product-42"], EX.price, None))
data.add((EX["product-42"], EX.price, Literal("12.50", datatype=XSD.decimal)))
conforms, _, _ = check(data)
assert conforms
print("repaired example conforms")
```

Az első ellenőrzés hibát talál, és a jelentés megnevezi a terméket, a tulajdonságot és a szabályt. Aztán a program kijavítja az árat, újra ellenőriz, és a termék átmegy.

A javítás itt helyes, mert tudjuk, hogy ez a mező ár. Ne csinálj számot mindenből, ami annak látszik. Egy irányítószám vagy egy SKU kezdődhet nullával, és számként elveszíti.

## A csapda: adat, amelyet senki sem ellenőriz

A cikkhez tartozó notebook öt terméket ellenőriz, ebből négy hibás. A fenti képen a jelentés csak hármat nevez meg.

Ez a negyedik:

```turtle
ex:no-type ex:sku "M-5" ; ex:price -3.00 .
```

Negatív az ára, és nincs márkája. De azt sem mondja magáról, hogy `ex:Product`. A shape csak termékeket néz, ezért ezt senki sem nézi meg. Ha ez lenne az egyetlen rekord a fájlodban, a SHACL azt jelentené, hogy minden rendben.

**Ezért ne csak a hibákat számold. Számold meg, hány rekordot ellenőrzött.** Ha az importban 500 termék volt, és a SHACL 480-at nézett meg, akkor a másik 20 az első problémád. A notebook ezt két sorral oldja meg.

Egy második shape-pel is elkaphatod őket. Az `sh:targetSubjectsOf ex:sku` mindent kiválaszt, aminek van SKU-ja, akármilyen típusú. Ott megkövetelheted a típust.

Ezt a csapdát részletesebben [egy külön cikkben](/blog/shacl-in-python-why-an-invalid-record-can-pass-validation/) nézem meg (angolul).

## Amit a SHACL nem tud megmondani

- **Hogy igaz-e az adat.** A 12.50-es ár akkor is átmegy, ha a bolt 15-öt kér.
- **Hogy két terméknek ugyanaz-e az SKU-ja.** Ez a shape egyszerre egy terméket néz.
- **Hogy a márka egy másik fájlban van-e.** Az ellenőrző csak azt a gráfot ismeri, amelyet adsz neki. Ha a márkáidat máshol tárolod, azokat is töltsd be, különben minden termék elbukik.

## Használd, mielőtt közzéteszel

Az ellenőrzés helye az importálás és a mások által használt gráf között van. Töltsd az új adatot egy külön gráfba, ellenőrizd, és csak akkor cseréld le a régi változatot, ha átment. A régit tartsd meg, hogy vissza tudj lépni.

Kezdd azzal a három-négy szabállyal, amelynek a megsértése tényleg elrontana valamit. Egy ötvenszabályos shape, amelyet mindenki figyelmen kívül hagy, kevesebbet ér, mint egy háromszabályos, amely megállítja az importálást.

A tudásgráfok [a doktori kutatásom](/hu/research/) témája. Ha vannak RDF-adataid, amelyekben senki sem bízik igazán, [írd meg, honnan származnak, és ki használja őket](/hu/contact/#project-request).

<small>Források: [W3C SHACL](https://www.w3.org/TR/shacl/), [pySHACL](https://github.com/RDFLib/pySHACL).</small>
