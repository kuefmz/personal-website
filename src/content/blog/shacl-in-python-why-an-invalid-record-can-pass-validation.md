---
title: "SHACL in Python: why an invalid record can pass validation"
description: "Suppose every product in a catalogue must have a SKU. You remove the SKU from one record, run SHACL validation in Python, and receive a report with no…"
publishedAt: "2026-12-14"
tags: ["SHACL", "Data engineering"]
category: "Engineering"
---

## The clean report that should worry you

Suppose every product in a catalogue must have a SKU. You remove the SKU from one record, run SHACL validation in Python, and receive a report with no violations. The tempting response is to weaken or rewrite the constraint. First ask a more basic question: did the validator select that record for validation at all?

A property constraint such as “SKU must occur at least once” does not, by itself, identify which resources are products. A node shape needs a target. If its target selects only nodes explicitly typed as Product, a resource with no such type may never become a focus node. Its missing SKU is then invisible to that shape.

This separates two questions that are easy to conflate. The first is whether each selected product has a SKU. The second is whether the data correctly identifies all products that should be selected. A clean report answers the first only for the nodes the shape reached.

## Build a three-record test

A small test graph makes target selection visible. Consider three resources: one typed as Product and supplied with a SKU; one typed as Product but missing a SKU; and one with a name but no Product type.

Here is a compact Turtle example:

@prefix ex: <https://example.test/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .

ex:good a ex:Product ;
    ex:sku "A-101" ;
    ex:name "Desk lamp" .

ex:missingSku a ex:Product ;
    ex:name "Reading lamp" .

ex:untyped
    ex:name "Floor lamp" .

The corresponding SHACL shape can be written as:

@prefix ex: <https://example.test/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .

ex:ProductShape
    a sh:NodeShape ;
    sh:targetClass ex:Product ;
    sh:property [
        sh:path ex:sku ;
        sh:minCount 1
    ] .

With this graph and shape, ex:missingSku should produce a validation result: it is targeted as a Product, but has no value for ex:sku. ex:good satisfies the constraint. ex:untyped is not selected by this target merely because it has a name or looks product-like to a person reading the data.

That third record is not evidence that the minCount constraint failed. It is evidence that targeting and constraint checking are separate stages. If the record is intended to represent a product, fix the data or the target strategy. If it is not a product, its absence from this particular validation is expected.

## Reproduce the result in Python

With pySHACL and RDFLib, keep the data graph and shapes graph separate so the test stays easy to inspect. A minimal pattern is:

from pyshacl import validate
from rdflib import Graph

data_graph = Graph()
data_graph.parse("products.ttl", format="turtle")

shapes_graph = Graph()
shapes_graph.parse("shapes.ttl", format="turtle")

conforms, report_graph, report_text = validate(
    data_graph,
    shacl_graph=shapes_graph,
)

print("Conforms:", conforms)
print(report_text)

For the three-record test, the expected outcome is non-conformance because the typed product without a SKU is selected and violates sh:minCount 1. The report should identify a focus node and the property constraint that failed. If the report instead says that the graph conforms, inspect the actual parsed graph and shapes graph before changing the rule.

A useful test asserts more than a Boolean. Check that the report contains a result for the expected resource, or at least that the expected focus node appears in the report graph. This guards against a test that passes for the wrong reason—for example, because the shape was not loaded or the target matched no nodes. Keep a separate test where all targeted products have SKUs and expect conformance there.

## Check what the validator actually sees

When a supposedly invalid record passes, work through the pipeline in order. First confirm that the record is present in the graph passed to validate. It may have been omitted during parsing, filtered before validation, or loaded into a different graph from the one supplied to pySHACL.

Next inspect its RDF types. In RDF, a resource being called “product” in a source file, database table, or application does not automatically give it an rdf:type statement. Look for a triple equivalent to:

ex:untyped rdf:type ex:Product .

Then inspect the shape’s target. sh:targetClass ex:Product is not a general instruction to examine every resource with a product-like name. It selects focus nodes according to the class information available to validation. If your data relies on subclass relationships or inferred types, confirm how those are represented and what inference settings your validation run uses. Do not assume that a validator will infer missing type information unless you have deliberately configured and tested that behaviour.

Also check namespaces and graph construction. ex:Product and a similarly labelled class in another namespace are different RDF terms. A typo in the IRI can leave the target with no matches while the shape remains syntactically valid.

## Compare expected records with selected nodes

A shape can only enforce a rule on nodes it reaches. If your source has an independent way to identify catalogue members, compare that expected set with the nodes carrying the type used by the shape.

For example, suppose the catalogue points to its products through ex:catalogueItem. Count or list those members independently, then compare them with resources explicitly typed ex:Product. In RDFLib, a diagnostic query might be:

from rdflib import Namespace, RDF

EX = Namespace("https://example.test/")

members = set(data_graph.objects(EX:catalogue, EX.catalogueItem))
typed_products = set(data_graph.subjects(RDF.type, EX.Product))

untyped_members = members - typed_products
unexpected_typed = typed_products - members

The exact predicate and catalogue node depend on your data model. The important idea is to use a source of expected membership that is not the same assertion being checked. If every product is supposed to be a catalogue member, an untyped catalogue member is a mapping or data-completeness issue, even if the product shape reports no violation for it.

This comparison is a useful diagnostic, not a replacement for SHACL. It can reveal that a mapping step failed to add rdf:type, while the property shape remains perfectly correct. It can also reveal the reverse: typed products that are not part of the expected catalogue set. Decide whether those differences are errors in your model, or legitimate records outside the catalogue.

## Choose targets to match the data model

Targeting by class is often appropriate when type assertions are reliable and part of the data contract. If catalogue membership is the authoritative definition of “product to validate,” a property-based target may be a better fit. For instance, sh:targetSubjectsOf ex:catalogueItem selects subjects of that predicate. Alternatively, a target can be defined with a SPARQL query when the membership rule needs more conditions.

Choose the target that expresses the intended population, rather than broadening it just to make a particular test fail. A target that selects every subject with a name may catch an untyped product, but it may also select people, categories, or other resources if those use the same predicate. A broader target can create false positives and make the shape harder to maintain.

Document the choice in the shape or its surrounding tests: what counts as a product, which triples establish that status, and whether type inference is expected. This makes a later change to the data mapping less likely to silently shrink the validation population.

## Make target coverage a first-class test

A robust validation suite tests both coverage and constraints. For a small fixture, write down the expected focus nodes: ex:good and ex:missingSku for the class-targeted shape. Then assert that the missing-SKU resource generates a result and that the valid one does not. Separately assert that an untyped resource is not selected by that target, unless your model says it should be.

For larger datasets, record simple counts during testing: expected catalogue members, typed products, and any differences between the sets. Counts are a useful alarm, but set comparisons are more informative because they identify which resources are missing or unexpected. Avoid relying on the overall conforms value alone; it cannot tell you whether the intended population was selected.

When a record passes unexpectedly, trace the path from source data to focus node: was it loaded, does it have the expected type or membership triple, does the shape target that pattern, and does the property constraint apply to the intended path? Only after those checks should you revise the constraint. In SHACL, a clean report can mean “the selected nodes satisfy the rule.” It does not necessarily mean “every record you meant to validate was selected.”

## Further reading

[Shacl validation python rdf data](https://jeniferciuciukiss.com/blog/shacl-validation-python-rdf-data/) · [Projects](https://jeniferciuciukiss.com/projects/)
