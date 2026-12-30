---
title: "Is It the Same Product? Matching Offers Across Shops and Languages"
description: "How to match the same product across online shops and languages: why similar titles mislead, which fields to trust, and when to ask a person. With Python code."
seoTitle: "Product Matching Across Shops and Languages"
publishedAt: 2026-09-13
updatedAt: 2026-12-30
tags: ["Product Matching", "Entity Resolution", "E-commerce", "Data Engineering", "Multilingual Data"]
category: "Data Engineering"
draft: false
downloads:
  - file: "ecommerce-product-matching-across-stores-languages/product-matching-test.xlsx"
    label: "Excel test sheet: finds the matches that would show a wrong price"
---

"Nora desk lamp 40 cm" and "Nora desk lamp 60 cm" have almost the same name. They are different products. "Nora desk lamp 40 cm" and "Schreibtischlampe Nora" have almost nothing in common. They are the same lamp.

If you compare prices between shops, this is the problem that decides whether people can trust you. I work on it for [Orgelia](/projects/orgelia/), where products come from several shops, countries and languages.

## Similar titles are the wrong place to start

I took six invented pairs and measured how similar their titles are. The result is in the picture above, and it is worse than useless:

- The three **most** similar pairs are all different products: another size, a set of four, another brand.
- The three **least** similar pairs are all the same product, in another language.

You cannot repair this with a better threshold. Wherever you draw the line, you merge the lamps of different sizes before you merge the German and the English one. Shops write titles for people, and people see "60 cm" at once. A similarity score sees two changed characters.

## Trust the fields, in this order

**1. What must not differ.** If both offers state a size or a pack quantity and they are not equal, stop. It is not the same thing to buy, however similar the rest looks.

**2. The barcode.** An EAN is the strongest sign you can get, but check it first. The last digit is calculated from the other twelve, so a few lines of code find most typing errors:

```python
def valid_ean(code):
    if len(code) != 13 or not code.isdigit():
        return False
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(code[:12]))
    return (10 - total % 10) % 10 == int(code[12])
```

Two more traps: a barcode that appears on several products in one shop proves nothing, and a field called `sku` is normally the shop's own number. It means nothing in another shop.

**3. Brand and name.** The same brand and a similar name are a good reason to look closer. They are not proof.

## Give your code a third answer

Most matching code can say yes or no. The most useful change is to allow a third answer: **ask a person**.

```python
def decide(a, b):
    for field in ("size", "pack"):
        if a[field] and b[field] and a[field] != b[field]:
            return "different", f"{field} differs"
    if valid_ean(a["ean"]) and valid_ean(b["ean"]):
        return ("same", "same valid EAN") if a["ean"] == b["ean"] else ("different", "EAN differs")
    if a["brand"] == b["brand"]:
        return "ask a person", "same brand, but no EAN to prove it"
    return "different", "brand differs"
```

On the six pairs, this finds the two that a barcode can prove, rejects the three wrong ones, and sends one to a person. It never merges two different products.

It also returns a reason. When somebody asks in three months why two offers are shown together, "same valid EAN" is an answer. A score of 0.87 is not.

## Why I prefer a missed match

The two possible mistakes do not cost the same.

If you miss a match, a visitor sees two separate products. That is a pity, and nobody is misled. If you merge two different products, you tell the visitor that one shop is much cheaper, and it is not true. They find out when the smaller lamp arrives.

So I keep the bar for "same" high, and accept that some real matches wait for a person.

## Test it with difficult pairs

If you test with random products, nearly every pair is obviously different and your result looks wonderful. Collect the pairs that look alike instead: other sizes, sets, translations, brands with one letter changed. Fifty of them teach you more than five thousand easy ones.

Let a person decide first, without seeing what the code said. Then count one number before all others: **of the pairs your system merged, how many are wrong?**

The Excel file below does that count. You enter the decisions, and it marks every pair that would show a wrong price in red.

## Where this belongs in your system

Match after you have cleaned the data and before you show it, never in the website itself. Then you can improve a rule without touching the pages. The steps around it are in [the article on the data pipeline](/blog/ecommerce-data-pipeline-scrape-normalize-enrich/).

Do you have product lists that should fit together and don't? [Send me two or three difficult examples](/contact/#project-request) and I'll tell you what I would try first.
