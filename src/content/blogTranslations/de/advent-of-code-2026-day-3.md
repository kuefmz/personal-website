---
title: "Mein Code brauchte 38 Sekunden, der von ChatGPT 0,04. Schuld war ein Wort"
description: "Advent of Code 2026, Tag 3: warum eine Liste statt eines Sets meine Python-Lösung etwa 1000-mal langsamer machte als die von ChatGPT, und wie du das in deinem eigenen Code findest."
seoTitle: "Advent of Code 2026, Tag 3: Liste oder Set"
---

An Tag 3 von Advent of Code 2026 haben meine Lösung und die von ChatGPT dieselben Antworten geliefert. Meine brauchte 37,9 Sekunden. Die von ChatGPT brauchte 35,5 Millisekunden und war damit etwa 1000-mal schneller.

Das meiste davon kommt von einer Entscheidung, die man leicht übersieht: Ich habe die Bäume in einer **Liste** gespeichert, ChatGPT in einem **Set**.

*Dieser Artikel erklärt, wie wir beide das Rätsel gelöst haben. Wenn du es noch selbst lösen möchtest, mach das zuerst.*

## Das Rätsel

Du bekommst die Karte eines Waldes und zählst die Quadrate, bei denen an allen vier Ecken ein Baum steht. In Teil 1 stehen die Quadrate gerade. In Teil 2 dürfen sie auch gedreht sein.

Meine Karte hatte 141 × 141 Felder und 1401 Bäume.

## Zweimal dieselbe Idee

Für Teil 2 hatten wir beide dieselbe Idee. Nimm zwei Bäume als eine Seite des Quadrats, dreh diese Seite um 90 Grad, und du weisst, wo die anderen zwei Ecken sein müssen. Dann schau nach, ob dort Bäume stehen.

Beim Nachschauen geht es schief:

```python
if corner in trees:
```

Diese Zeile sieht in beiden Programmen gleich aus. Ist `trees` aber eine Liste, dann beginnt Python beim ersten Baum und vergleicht einen nach dem anderen, bis die Ecke gefunden oder die Liste zu Ende ist. Bei 1401 Bäumen sind das bis zu 1401 Vergleiche. Ist `trees` ein Set, dann geht Python direkt an die richtige Stelle, egal wie viele Bäume es gibt.

Bei einem einzigen Mal würdest du das nie merken. Diese Zeile läuft aber für jedes Paar von Bäumen, und 1401 Bäume ergeben fast zwei Millionen Paare.

Der Test: Nur mit diesem einen geänderten Wort findet mein Programm dieselben Quadrate in 0,9 Sekunden statt in 69. Beide Zeiten sind auf einem anderen, langsameren Computer gemessen als die Tabelle unten. Der Rest des Abstands zu ChatGPT kommt vom nächsten Unterschied.

## So wächst es

Das Bild oben zeigt dieselbe Suche zweimal in erzeugten Wäldern, einmal mit einer Liste und einmal mit einem Set. Verdoppelt sich die Zahl der Bäume, dann braucht die Version mit dem Set etwa viermal so lange. Die Version mit der Liste wird noch schneller schlechter, weil es mehr Prüfungen gibt **und** jede Prüfung langsamer ist.

Darum übersteht solcher Code die Tests. Mit 50 Bäumen sind beide sofort fertig.

## Der nächste Unterschied: jedes Quadrat einmal zählen

Ein Quadrat hat vier Ecken, also kann man es von jeder seiner Seiten aus finden. Mein Programm durfte es mehrmals finden, und ich habe die fertigen Quadrate in einem Set gespeichert, um die doppelten loszuwerden.

ChatGPT hat stattdessen eine Regel aufgestellt: Ein Quadrat darf nur von seiner obersten Ecke aus gefunden werden. Dann muss man nichts entfernen und sich nichts merken. Bei Teil 1 ging es noch weiter und speicherte jede Zeile der Karte als eine grosse Zahl. So vergleicht eine einzige Operation zwei ganze Zeilen.

## Die Zahlen

| | Ich | ChatGPT |
| --- | ---: | ---: |
| Laufzeit, beide Teile und beide Eingaben | 37,9 s | 35,5 ms |
| Höchster Speicherbedarf | 479,4 KiB | 208,0 KiB |
| Zeilen, die nicht leer sind | 68 | 32 |

## Such das in deinem eigenen Code

Such nach `in` innerhalb einer Schleife und schau, was rechts davon steht. Ist es eine Liste mit mehr als ein paar Dutzend Einträgen und du fragst nur, ob etwas drin ist, dann schreib vor die Schleife einmal das:

```python
trees = set(trees)
```

Die Einträge müssen hashbar sein, Tupel gehen also und Listen nicht. Und ein Set vergisst die Reihenfolge und die doppelten Einträge. Behalte die Liste zusätzlich, wenn du sie brauchst.

Das gibt es nicht nur bei Rätseln. «Ist diese Person schon im Import?» oder «Hatten wir diese Rechnungsnummer schon?» ist dieselbe Zeile Code, mit deinen Daten.

[Beide Programme sind auf GitHub](https://github.com/kuefmz/aoc_2026/tree/main/day3), und die anderen Tage findest du in [der Serie](/blog/advent-of-code-2026/) (auf Englisch). Hast du ein Skript, das jeden Monat langsamer wird? [Erzähl mir, was es macht](/de/contact/#project-request).

<small>Gemessen mit CPython 3.12.16, ohne den Start von Python: ein Lauf meines Programms und der Median aus fünf Läufen von dem von ChatGPT. Den Speicher habe ich separat mit `tracemalloc` gemessen.</small>
