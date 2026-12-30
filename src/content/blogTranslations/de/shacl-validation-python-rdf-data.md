---
title: "SHACL in Python: Finde fehlerhafte RDF-Daten, bevor es andere tun"
description: "Ein SHACL-Tutorial in Python mit pySHACL: ein Shape schreiben, RDF-Daten prüfen, den Bericht lesen und die Falle vermeiden, in der kaputte Daten ungeprüft durchkommen."
seoTitle: "SHACL-Validierung in Python: ein Tutorial"
downloads:
  - file: "shacl-validation-python-rdf-data/shapes.ttl"
    label: "Das SHACL-Shape aus dem Artikel"
  - file: "shacl-validation-python-rdf-data/data.ttl"
    label: "Die Beispieldaten mit dem versteckten Fehler"
---

In RDF kannst du fast alles sagen. Das ist seine Stärke und zugleich der Grund, warum ein Produkt ohne Preis, oder mit einem Preis, der eigentlich ein Text ist, ohne Warnung in deinem Graphen landet. Du merkst es, wenn eine Anwendung kaputtgeht.

SHACL ist der W3C-Standard, um das zu prüfen. Du beschreibst, wie ein guter Datensatz aussieht, und ein Validator listet alles auf, was nicht passt. In Python braucht das etwa zwanzig Zeilen.

Am Ende zeige ich einen kaputten Datensatz, der ohne jede Meldung durchkommt. Wenn du nur einen Abschnitt liest, dann [diesen](#die-falle-daten-die-niemand-prüft).

## Was wir prüfen

Jedes Produkt in unserem kleinen Katalog braucht:

- genau eine SKU, und sie ist ein Text;
- genau einen Preis, und er ist eine Dezimalzahl und nicht negativ;
- genau eine Marke, und sie ist im Graphen bekannt.

Als SHACL-Shape geschrieben sieht das so aus. Speichere es als `shapes.ttl`.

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

Lies es von oben. `sh:targetClass` sagt, wer geprüft wird: alles vom Typ `ex:Product`. Dann kommt ein Block pro Eigenschaft. `sh:minCount 1` heisst, dass sie da sein muss, `sh:maxCount 1` heisst nicht zweimal, und `sh:datatype` sagt, was für ein Wert es ist.

In einem echten Shop würde der Preis zu einem Angebot gehören, mit Währung und Datum. Ein Preis pro Produkt hält das Beispiel kurz.

## Ein Fehler, den man nicht sieht

Speichere das als `data.ttl`. Es sieht gut aus, und es ist falsch:

```turtle
@prefix ex: <https://example.org/catalog/> .

ex:brand-7 a ex:Brand .
ex:product-42 a ex:Product ;
    ex:sku "SKU-42" ;
    ex:price "12.50" ;
    ex:brand ex:brand-7 .
```

Der Preis steht in Anführungszeichen. Für RDF ist `"12.50"` ein Text und `12.50` eine Zahl. Mit dem ersten kannst du nicht rechnen, und eine Abfrage nach allen Produkten unter 20 Franken kann ihn übersehen.

## Die Prüfung ausführen

Installiere die zwei Pakete mit `python -m pip install pyshacl rdflib`. Speichere das Programm als `validate_catalog.py` im selben Ordner und starte es.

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

Die erste Prüfung schlägt fehl, und der Bericht nennt das Produkt, die Eigenschaft und die Regel. Dann repariert das Programm den Preis und prüft noch einmal, und das Produkt kommt durch.

Die Reparatur ist hier richtig, weil wir wissen, dass dieses Feld ein Preis ist. Mach nicht aus allem eine Zahl, was wie eine aussieht. Eine Postleitzahl oder eine SKU kann mit einer Null beginnen, und als Zahl verliert sie die.

## Die Falle: Daten, die niemand prüft

Das Notebook zu diesem Artikel prüft fünf Produkte, vier davon sind kaputt. Der Bericht im Bild oben nennt nur drei.

Das ist das vierte:

```turtle
ex:no-type ex:sku "M-5" ; ex:price -3.00 .
```

Es hat einen negativen Preis und keine Marke. Es sagt aber auch nicht, dass es ein `ex:Product` ist. Das Shape schaut nur Produkte an, also schaut niemand dieses an. Wäre es der einzige Datensatz in deiner Datei, dann würde SHACL melden, dass alles in Ordnung ist.

**Zähl also nicht nur die Fehler. Zähl, wie viele Datensätze geprüft wurden.** Wenn dein Import 500 Produkte hatte und SHACL 480 angeschaut hat, dann sind die anderen 20 dein erstes Problem. Das Notebook macht das mit zwei Zeilen.

Du kannst sie auch mit einem zweiten Shape fangen. `sh:targetSubjectsOf ex:sku` wählt alles aus, was eine SKU hat, egal von welchem Typ. Dort kannst du den Typ verlangen.

Genauer schaue ich mir diese Falle in [einem eigenen Artikel](/blog/shacl-in-python-why-an-invalid-record-can-pass-validation/) an (auf Englisch).

## Was SHACL dir nicht sagen kann

- **Ob die Daten wahr sind.** Ein Preis von 12.50 kommt durch, auch wenn der Shop 15 verlangt.
- **Ob zwei Produkte dieselbe SKU haben.** Dieses Shape schaut ein Produkt nach dem anderen an.
- **Ob die Marke in einer anderen Datei steht.** Der Validator kennt nur den Graphen, den du ihm gibst. Sind deine Marken anderswo gespeichert, dann lade sie auch, sonst fällt jedes Produkt durch.

## Nutze es, bevor du veröffentlichst

Setz die Prüfung zwischen deinen Import und den Graphen, den andere benutzen. Lade die neuen Daten in einen eigenen Graphen, prüfe ihn und ersetze die alte Version nur, wenn er durchkommt. Behalte die alte, damit du zurück kannst.

Beginne mit den drei oder vier Regeln, deren Verletzung wirklich etwas kaputt macht. Ein Shape mit fünfzig Regeln, die alle ignorieren, ist weniger wert als eines mit dreien, die den Import stoppen.

Knowledge Graphs sind das Thema [meiner Doktorarbeit](/de/research/). Wenn du RDF-Daten hast, denen niemand so ganz traut, [erzähl mir, woher sie kommen und wer sie benutzt](/de/contact/#project-request).

<small>Quellen: [W3C SHACL](https://www.w3.org/TR/shacl/), [pySHACL](https://github.com/RDFLib/pySHACL).</small>
