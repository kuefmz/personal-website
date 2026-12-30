---
title: "Ist das dasselbe Produkt? Angebote über Shops und Sprachen hinweg abgleichen"
description: "Wie du dasselbe Produkt in mehreren Onlineshops und Sprachen erkennst: warum ähnliche Titel täuschen, welchen Feldern du trauen kannst und wann ein Mensch entscheiden soll. Mit Python-Code."
seoTitle: "Produktabgleich über Shops und Sprachen hinweg"
downloads:
  - file: "ecommerce-product-matching-across-stores-languages/de/product-matching-test.xlsx"
    label: "Excel-Test, der die Treffer findet, die einen falschen Preis zeigen würden"
---

«Nora desk lamp 40 cm» und «Nora desk lamp 60 cm» heissen fast gleich. Es sind verschiedene Produkte. «Nora desk lamp 40 cm» und «Schreibtischlampe Nora» haben fast nichts gemeinsam. Es ist dieselbe Lampe.

Wer Preise zwischen Shops vergleicht, steht und fällt mit diesem Problem. Davon hängt ab, ob man dir vertrauen kann. Ich arbeite daran für [Orgelia](/de/projects/orgelia/), wo die Produkte aus mehreren Shops, Ländern und Sprachen kommen.

## Ähnliche Titel sind der falsche Anfang

Ich habe sechs erfundene Paare genommen und gemessen, wie ähnlich ihre Titel sind. Das Ergebnis siehst du im Bild oben, und es ist schlimmer als nutzlos:

- Die drei **ähnlichsten** Paare sind alles verschiedene Produkte: eine andere Grösse, ein Viererset, eine andere Marke.
- Die drei **unähnlichsten** Paare sind alles dieselben Produkte, nur in einer anderen Sprache.

Mit einem besseren Schwellenwert lässt sich das nicht reparieren. Egal, wo du die Grenze ziehst: Du wirfst die Lampen in verschiedenen Grössen zusammen, bevor du die deutsche und die englische zusammenbringst. Shops schreiben Titel für Menschen, und Menschen sehen «60 cm» sofort. Ein Ähnlichkeitswert sieht zwei geänderte Zeichen.

## Vertrau den Feldern, in dieser Reihenfolge

**1. Was nicht abweichen darf.** Wenn beide Angebote eine Grösse oder Stückzahl nennen und die nicht gleich ist, hör auf. Man kauft dann nicht dasselbe, egal wie ähnlich der Rest aussieht.

**2. Der Strichcode.** Eine EAN ist das stärkste Zeichen, das du bekommen kannst, aber prüf sie zuerst. Die letzte Ziffer wird aus den anderen zwölf berechnet, deshalb finden ein paar Zeilen Code die meisten Tippfehler:

```python
def valid_ean(code):
    if len(code) != 13 or not code.isdigit():
        return False
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(code[:12]))
    return (10 - total % 10) % 10 == int(code[12])
```

Noch zwei Fallen: Ein Strichcode, der in einem Shop bei mehreren Produkten steht, beweist nichts. Und ein Feld namens `sku` ist meistens die eigene Nummer des Shops. In einem anderen Shop bedeutet sie nichts.

**3. Marke und Name.** Dieselbe Marke und ein ähnlicher Name sind ein guter Grund, genauer hinzuschauen. Ein Beweis sind sie nicht.

## Gib deinem Code eine dritte Antwort

Die meisten Programme zum Abgleichen können Ja oder Nein sagen. Am meisten bringt es, eine dritte Antwort zu erlauben: **einen Menschen fragen**.

```python
def decide(a, b):
    for field in ("size", "pack"):
        if a[field] and b[field] and a[field] != b[field]:
            return "verschieden", f"{field} ist anders"
    if valid_ean(a["ean"]) and valid_ean(b["ean"]):
        return ("gleich", "gleiche gültige EAN") if a["ean"] == b["ean"] else ("verschieden", "EAN ist anders")
    if a["brand"] == b["brand"]:
        return "Mensch fragen", "gleiche Marke, aber keine EAN als Beweis"
    return "verschieden", "Marke ist anders"
```

Bei den sechs Paaren findet das die zwei, die ein Strichcode beweisen kann, lehnt die drei falschen ab und schickt eines an einen Menschen. Zwei verschiedene Produkte wirft es nie zusammen.

Ausserdem gibt es einen Grund zurück. Wenn in drei Monaten jemand fragt, warum zwei Angebote zusammen gezeigt werden, dann ist «gleiche gültige EAN» eine Antwort. Ein Wert von 0,87 ist keine.

## Warum mir ein verpasster Treffer lieber ist

Die zwei möglichen Fehler kosten nicht gleich viel.

Verpasst du einen Treffer, dann sieht man zwei getrennte Produkte. Das ist schade, aber niemand wird getäuscht. Wirfst du zwei verschiedene Produkte zusammen, dann erzählst du, dass ein Shop viel billiger ist, und das stimmt nicht. Man merkt es, wenn die kleinere Lampe ankommt.

Deshalb lege ich die Latte für «gleich» hoch und nehme in Kauf, dass ein paar echte Treffer auf einen Menschen warten.

## Teste mit schwierigen Paaren

Wenn du mit zufälligen Produkten testest, sind fast alle Paare offensichtlich verschieden, und dein Ergebnis sieht grossartig aus. Sammle lieber Paare, die sich ähnlich sehen: andere Grössen, Sets, Übersetzungen, Marken mit einem anderen Buchstaben. Fünfzig davon lehren dich mehr als fünftausend einfache.

Lass zuerst einen Menschen entscheiden, der nicht sieht, was der Code gesagt hat. Dann zähl vor allem eines: **Wie viele der Paare, die dein System zusammengelegt hat, sind falsch?**

Die Excel-Datei unten zählt genau das. Du trägst die Entscheidungen ein, und sie markiert jedes Paar rot, das einen falschen Preis zeigen würde.

## Wohin das in deinem System gehört

Gleiche ab, nachdem du die Daten bereinigt hast und bevor du sie zeigst, aber nie in der Website selbst. Dann kannst du eine Regel verbessern, ohne die Seiten anzufassen. Die Schritte davor und danach stehen im [Artikel über die Datenpipeline](/blog/ecommerce-data-pipeline-scrape-normalize-enrich/) (auf Englisch).

Hast du Produktlisten, die zusammenpassen sollten und es nicht tun? [Schick mir zwei oder drei schwierige Beispiele](/de/contact/#project-request), und ich sage dir, was ich zuerst versuchen würde.
