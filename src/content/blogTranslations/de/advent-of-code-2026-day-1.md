---
title: "Ich brauchte 14 Minuten, ChatGPT eine. Unser Code war gleich schnell"
description: "Advent of Code 2026, Tag 1: meine Python-Lösung gegen die von ChatGPT. Gleich schnell, halb so viel Code und ein Test, der zeigt, ab wann der Unterschied zählt."
seoTitle: "Advent of Code 2026, Tag 1: Python gegen ChatGPT"
---

An Tag 1 von Advent of Code 2026 habe ich beide Teile in etwa 14 Minuten gelöst. ChatGPT brauchte ungefähr eine. Dann habe ich die zwei Programme gemessen, und sie waren gleich schnell: 544 gegen 540 Mikrosekunden.

Kann man von der kürzeren Lösung also etwas lernen? Ja, aber man sieht es erst, wenn die Liste länger wird.

*Dieser Artikel erklärt, wie wir beide das Rätsel gelöst haben. Wenn du es noch selbst lösen möchtest, mach das zuerst.*

## Das Rätsel

Du bekommst eine lange Liste mit IDs. Teil 1 fragt nach den drei häufigsten, miteinander multipliziert. Teil 2 fragt dasselbe für die drei seltensten.

## Meine Lösung: zählen, sortieren, drei nehmen

Ich habe die IDs in einem Dictionary gezählt, alle nach ihrer Häufigkeit sortiert und drei vom Ende genommen. Kurz gesagt passiert das:

```python
counts = {}
for line in file:
    line = line.rstrip("\n")
    if line not in counts:
        counts[line] = 1
    else:
        counts[line] += 1

ordered = sorted(counts.items(), key=lambda x: x[1])
top_three = ordered[-3:]
```

Das ist richtig und leicht zu lesen. Für Teil 2 habe ich die Funktion kopiert und drei vom anderen Ende genommen.

## Die Lösung von ChatGPT: gar nicht erst sortieren

```python
from collections import Counter
from heapq import nsmallest

counts = Counter(int(line) for line in file if line.strip())
top_three = counts.most_common(3)
bottom_three = nsmallest(3, counts, key=counts.__getitem__)
```

`Counter` ersetzt meine ganze Schleife. `most_common(3)` und `nsmallest(3, ...)` gehen die IDs einmal durch und merken sich nur die drei besten bis dahin. Alle anderen werden nie geordnet, denn danach hat niemand gefragt.

## Die Zahlen

| | Ich | ChatGPT |
| --- | ---: | ---: |
| Zeit zum Schreiben | etwa 14 Minuten | etwa 1 Minute |
| Laufzeit, beide Teile und beide Eingaben | 544,4 µs | 540,4 µs |
| Höchster Speicherbedarf | 67,3 KiB | 50,3 KiB |
| Zeilen, die nicht leer sind | 38 | 19 |

Die Version von ChatGPT ist halb so lang und braucht ein Viertel weniger Speicher. Die Zeiten zum Schreiben sind nur das, was an diesem Tag passiert ist. Ich habe sie nicht unter gleichen Bedingungen gemessen.

Bei der Laufzeit steht es aber unentschieden. Meine Eingabe hatte 2012 Zeilen und nur 500 verschiedene IDs. 500 Dinge sind so schnell sortiert, dass das Lesen der Datei die meiste Zeit braucht.

## Ab wann zählt der Unterschied?

Das Notebook zu diesem Artikel vergleicht nur den Schritt, in dem wir uns unterscheiden, mit erzeugten Listen, die immer länger werden. Das ist das Bild oben.

| Verschiedene IDs | Alle sortieren | Nur drei behalten |
| ---: | ---: | ---: |
| 500 | 0,05 ms | 0,03 ms |
| 50 000 | 12 ms | 2 ms |
| 200 000 | 63 ms | 11 ms |

Bei 200 000 verschiedenen IDs dauert es etwa fünfmal so lange, alles zu sortieren. Läuft das einmal am Tag, dann ist es immer noch egal. Läuft es bei jedem Besuch einer Website, dann nicht.

## Was ich mitnehme

**Frag dich, wie viel vom Ergebnis du wirklich brauchst.** Wenn du eine Liste sortierst und dann die ersten drei nimmst, wirfst du einen Teil deiner Arbeit weg. In Python gibt es dafür `heapq.nlargest`, `heapq.nsmallest` und `Counter.most_common`.

**Miss mit der Grösse, die du wirklich haben wirst.** Nur mit meiner Rätsel-Eingabe hätte ich sagen können, dass beide Lösungen gleich gut sind. Nur mit den längeren Listen hätte ich sagen können, dass meine langsam ist. Beides stimmt, für verschiedene Daten.

An [Tag 3](/de/blog/advent-of-code-2026-day-3/) stand es gar nicht unentschieden: 38 Sekunden gegen 0,04. Alle Tage findest du in [der Serie](/blog/advent-of-code-2026/) (auf Englisch), und [beide Programme sind auf GitHub](https://github.com/kuefmz/aoc_2026/tree/main/day1).

<small>Gemessen mit CPython 3.12.16: der Median aus neun Durchgängen mit je 250 Läufen, ohne den Start von Python. Der Speicher ist der Median aus fünf Läufen mit `tracemalloc`. Die längeren Listen habe ich separat auf einem anderen Computer gemessen, vergleiche sie also nur untereinander.</small>
