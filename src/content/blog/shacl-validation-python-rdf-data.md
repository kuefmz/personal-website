---
title: "SHACL in Python: Find Bad RDF Data Before Your Users Do"
description: "A SHACL tutorial in Python with pySHACL: write a shape, validate RDF data, read the report, and avoid the trap where broken data passes unchecked."
seoTitle: "SHACL Validation in Python: a Tutorial"
publishedAt: 2026-10-12
updatedAt: 2026-12-30
tags: ["SHACL", "RDF", "Python", "Knowledge Graphs", "Data Quality"]
category: "Knowledge Graphs"
draft: false
downloads:
  - file: "shacl-validation-python-rdf-data/shapes.ttl"
    label: "The SHACL shape from the article"
  - file: "shacl-validation-python-rdf-data/data.ttl"
    label: "The example data with the hidden mistake"
---

RDF lets you say almost anything. That's its strength, and the reason why a product without a price, or with a price that is really a piece of text, gets into your graph without a warning. You notice when an application breaks.

SHACL is the W3C standard for checking this. You describe what a good record looks like, and a validator lists everything that doesn't fit. In Python it takes about twenty lines.

At the end I show a broken record that passes the check without any message. If you only read one section, read [that one](#the-trap-data-that-nobody-checks).

## What we check

Every product in our small catalog needs:

- exactly one SKU, which is text;
- exactly one price, which is a decimal number and not negative;
- exactly one brand, which is known in the graph.

Written as a SHACL shape, that is the following. Save it as `shapes.ttl`.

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

Read it from the top. `sh:targetClass` says who is checked: everything of the type `ex:Product`. Then there is one block for each property. `sh:minCount 1` means it must be there, `sh:maxCount 1` means not twice, and `sh:datatype` says what kind of value it is.

In a real shop the price would belong to an offer, with a currency and a date. One price per product keeps the example short.

## A mistake you can't see

Save this as `data.ttl`. It looks fine, and it is wrong:

```turtle
@prefix ex: <https://example.org/catalog/> .

ex:brand-7 a ex:Brand .
ex:product-42 a ex:Product ;
    ex:sku "SKU-42" ;
    ex:price "12.50" ;
    ex:brand ex:brand-7 .
```

The price stands in quotation marks. For RDF, `"12.50"` is a text and `12.50` is a number. You can't calculate with the first one, and a query for all products under 20 francs can miss it.

## Run the check

Install the two packages with `python -m pip install pyshacl rdflib`. Save the program as `validate_catalog.py` in the same folder and start it.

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

The first check fails and the report names the product, the property and the rule. Then the program repairs the price and checks again, and the product passes.

The repair is right here because we know that this field is a price. Don't turn everything that looks like a number into one. A postal code or an SKU can start with a zero, and as a number it loses it.

## The trap: data that nobody checks

The notebook for this article checks five products, four of them broken. The report in the picture above names only three.

This is the fourth:

```turtle
ex:no-type ex:sku "M-5" ; ex:price -3.00 .
```

It has a negative price and no brand. But it also doesn't say that it is an `ex:Product`. The shape only looks at products, so nobody looks at this one. If it were the only record in your file, SHACL would report that everything is fine.

**So don't only count the errors. Count how many records were checked.** If your import had 500 products and SHACL looked at 480, the 20 others are your first problem. The notebook does this with two lines.

You can also catch them with a second shape. `sh:targetSubjectsOf ex:sku` selects everything that has an SKU, whatever its type. There, you can require the type.

I look at this trap in more detail in [a separate article](/blog/shacl-in-python-why-an-invalid-record-can-pass-validation/).

## What SHACL can't tell you

- **If the data is true.** A price of 12.50 passes, also when the shop asks for 15.
- **If two products have the same SKU.** This shape looks at one product at a time.
- **If the brand is in another file.** The validator only knows the graph you give it. If your brands are stored elsewhere, load them too, or every product fails.

## Use it before you publish

Put the check between your import and the graph that people use. Load the new data into a separate graph, validate it, and replace the old version only when it passes. Keep the old one, so you can go back.

Start with the three or four rules that would really break something. A shape with fifty rules that everybody ignores is worth less than one with three that stop the import.

Knowledge graphs are the subject of [my PhD research](/research/). If you have RDF data that nobody quite trusts, [tell me where it comes from and who uses it](/contact/#project-request).

<small>Sources: [W3C SHACL](https://www.w3.org/TR/shacl/), [pySHACL](https://github.com/RDFLib/pySHACL).</small>
