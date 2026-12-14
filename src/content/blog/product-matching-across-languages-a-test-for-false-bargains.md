---
title: "Product matching across languages: a test for false bargains"
description: "A German listing says “2er-Set”. An English listing says “single”. The names may point to the same product family, and a multilingual similarity model may…"
publishedAt: "2026-12-14"
tags: ["Product matching", "Data engineering"]
category: "Engineering"
---

## The bargain that is not a bargain

A German listing says “2er-Set”. An English listing says “single”. The names may point to the same product family, and a multilingual similarity model may put them close together. Yet comparing their prices as though they described the same offer would be a mistake: one listing specifies two items, the other one.

This is the difference between recognising a product and matching an offer. Product recognition asks whether two descriptions concern the same kind of thing. Offer matching asks whether they describe the same purchasable unit, with the same relevant contents and configuration. A comparison can succeed at the first task and fail at the second.

That failure can make a higher price look like a bargain, or a low price look like a fair equivalent when it buys less. The remedy is not simply to demand more textual similarity. It is to test whether the details that determine what the customer receives actually agree.

## Make the difficult pairs intentional

A useful test set should contain pairs designed to expose specific mistakes, not just a random sample of listings. Start with a common product family and construct pairs that differ in exactly one detail. If several details change at once, a wrong decision will be harder to interpret: was the model confused by the quantity, the product generation, or the kit contents?

For example, consider “2er-Set” and “Einzelstück” descriptions of an otherwise matching item. That is a pack-size contrast. Next, pair a “Starter-Kit” with a “Nachfüllpack” that serves the same product family. The names may share many words, but the offer types differ. Then compare an earlier generation with a newer generation, keeping the rest of the description as similar as possible.

Include a translated pair with identical contents as well. For instance, one listing might describe a two-piece set in German and another the same two-piece set in English. This tests whether the system can cross language boundaries without treating translation itself as evidence of difference.

Keep the examples explicit about what is held constant and what changes. Record the relevant descriptions, the intended distinction, and the expected outcome before evaluating a model. This creates a small but informative challenge set: a collection of cases that makes errors visible rather than hiding them in an overall score.

Use German examples with Swiss spelling where applicable. For example, “Einzelstück” and “Nachfüllpack” avoid relying on a difference in spelling conventions to create the contrast. The important distinction is the offer, not the orthography.

## Label the offer, not just the product

Give every pair one of three labels: identical offer unit, related product, or uncertain.

“Identical offer unit” means the descriptions support a comparison of the same purchasable quantity and configuration. A translated pair with matching contents and pack size can belong here even if the wording differs substantially. The label concerns what is offered, not whether the titles look alike.

“Related product” means the descriptions point to the same family or intended use but differ in a material offer detail. A two-pack and a single item belong here. So do a refill and a starter kit when their contents differ, or two generations that should not be treated as interchangeable offers. The items may be closely related; that is precisely why they are tempting false matches.

“Uncertain” is for cases where the text does not establish the offer unit. A title may omit quantity, use an ambiguous bundle term, or refer to a variant without describing it. Do not turn missing information into a confident match. Uncertainty is a useful result: it shows where the data or review process needs attention.

Have reviewers apply the labels using the same short rule: would a customer receive the same offer unit if they bought either listing? If the available descriptions do not answer that question, use “uncertain”. When two reviewers disagree, keep the disagreement visible and clarify the rule rather than quietly forcing the pair into a convenient category.

## Measure accepted matches that are truly comparable

Once the pairs are labelled, run the matching process and inspect the pairs it accepts. The central measure is straightforward: how many accepted matches belong to “identical offer unit”?

Calculate that share across the accepted pairs, and also inspect the underlying cases. A single summary number can conceal a troubling pattern. If most errors involve two-pack versus single-item descriptions, quantity handling needs attention. If errors cluster around starter kits and refills, the issue may be offer type. If translated pairs are often rejected, language variation may be overwhelming useful signals.

Keep the three labels visible when reporting results. Treating “related product” and “uncertain” as the same outcome blurs an important distinction. A related product is known to differ in a relevant way; an uncertain pair lacks enough evidence to decide. These call for different actions: the former should not be compared as identical, while the latter may need more information or human review.

Also inspect rejected pairs separately. A translated pair with identical contents that the model rejects is a false negative for the matching task. This matters because a system can avoid some false bargains simply by rejecting everything, while becoming unhelpful for legitimate cross-language comparisons. The goal is not maximum acceptance or maximum caution. It is useful matching with clear boundaries.

## Why a higher threshold may miss the point

A common response to false matches is to raise the similarity threshold. That can remove some weakly related pairs, but it does not necessarily resolve the underlying problem. A pair of near-identical descriptions can remain highly similar even when one says “2er-Set” and the other “single”. A faithful translation, meanwhile, may use different word order or vocabulary and fall below the stricter cutoff.

This creates an asymmetry: the system may punish harmless linguistic variation while overlooking a small, decisive number. Similarity is useful for finding candidates, but textual closeness is not a reliable substitute for comparing structured offer details.

Threshold changes should therefore be tested against both sides of the challenge set. After any adjustment, check whether the difficult quantity and kit pairs are rejected more consistently, and whether translated pairs with identical contents are still accepted. If the first improves while the second collapses, the change has traded one failure for another.

A threshold can still be useful as part of a review policy. For example, high-confidence candidates might proceed to a structured comparison, while lower-confidence candidates go to review. But the threshold should not be asked to infer offer equivalence from wording alone when the decisive attributes can be extracted directly.

## Put quantity and configuration in their own fields

Extract quantity into a dedicated field rather than leaving it embedded in a title. A simple representation might separate product family, count, and offer type: “item family”, “2”, “set”. A single listing would carry a count of “1” if that is clearly stated, while a refill or starter kit would receive a distinct offer-type value.

The extraction process should preserve the source phrase as well as the interpreted field. If “2er-Set” becomes quantity 2, retaining the original text makes the result auditable. If the parser encounters a phrase whose meaning is unclear, it should not guess. Send unresolved quantities to review and record why the field could not be assigned.

Apply the same principle to starter kits and refills. Quantity alone cannot express whether a package contains a complete kit or replenishment items. Use a separate configuration field, and compare it only when the descriptions provide enough evidence. For old versus new generations, capture a generation or version attribute when available. If it is absent, mark the comparison uncertain rather than assuming that two similar names identify the same version.

These fields need not be perfect to help. Even partial extraction can make the system’s reasoning clearer: it can first identify candidate products, then check whether quantity and configuration agree, and finally route unresolved cases for review. That is more informative than a single similarity score, because it shows which detail determined the outcome.

## Turn the test into a routine

Treat the difficult-pair set as a small regression test. Whenever the matching logic, translation handling, or extraction rules change, run the same examples again. Record which pairs were accepted, rejected, or sent for review, and compare those outcomes with the labels. Add new examples when a recurring ambiguity appears, but keep the original cases so improvements can be checked over time.

Make the review instructions practical. Ask reviewers to identify the offer unit, not to decide whether two products are broadly similar. Provide a place to note the decisive phrase, such as “2er-Set”, “refill”, or a generation marker. That note can later show whether an error came from extraction, interpretation, or the matching decision.

The guiding question remains simple: are these descriptions about the same product family, or do they describe the same offer a customer would receive? Similarity can help answer the first. A careful test set, explicit labels, and structured quantity and configuration fields help answer the second. When the evidence is incomplete, uncertainty is safer—and more honest—than a false bargain.

## Further reading

[Knowledge graph vs relational product data](https://jeniferciuciukiss.com/blog/knowledge-graph-vs-relational-product-data/) · [Ecommerce product matching across stores languages](https://jeniferciuciukiss.com/blog/ecommerce-product-matching-across-stores-languages/)
