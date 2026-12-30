---
title: "Nekem 14 perc kellett, a ChatGPT-nek egy. A kódunk ugyanolyan gyors volt"
description: "Advent of Code 2026, 1. nap: az én Python-megoldásom a ChatGPT-é ellen. Azonos sebesség, feleannyi kód, és egy teszt, amely megmutatja, mikortól számít a különbség."
seoTitle: "Advent of Code 2026, 1. nap: Python és ChatGPT"
---

Az Advent of Code 2026 első napján körülbelül 14 perc alatt oldottam meg mindkét részt. A ChatGPT-nek nagyjából egy perc kellett. Aztán megmértem a két programot, és ugyanolyan gyorsak voltak: 544 mikroszekundum az 540 ellen.

Lehet akkor bármit tanulni a rövidebb megoldásból? Igen, de csak akkor látszik, amikor hosszabb lesz a lista.

*Ez a cikk elmagyarázza, hogyan oldottuk meg a feladványt. Ha még magad szeretnéd megoldani, előbb azt csináld.*

## A feladvány

Kapsz egy hosszú listát azonosítókkal. Az 1. rész a három leggyakoribbat kéri, összeszorozva. A 2. rész ugyanezt a három legritkábbal.

## Az én megoldásom: megszámolni, rendezni, hármat elvenni

Egy szótárban megszámoltam az azonosítókat, mindet gyakoriság szerint rendeztem, és elvettem hármat a végéről. Röviden ez történik:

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

Helyes és könnyen olvasható. A 2. részhez lemásoltam a függvényt, és a másik végéről vettem el hármat.

## A ChatGPT megoldása: egyáltalán nem rendezni

```python
from collections import Counter
from heapq import nsmallest

counts = Counter(int(line) for line in file if line.strip())
top_three = counts.most_common(3)
bottom_three = nsmallest(3, counts, key=counts.__getitem__)
```

A `Counter` az egész ciklusomat kiváltja. A `most_common(3)` és az `nsmallest(3, ...)` egyszer megy végig az azonosítókon, és csak az addigi három legjobbat jegyzi meg. A többit sosem rakja sorba, mert azt senki nem kérte.

## A számok

| | Én | ChatGPT |
| --- | ---: | ---: |
| A megírás ideje | kb. 14 perc | kb. 1 perc |
| Futási idő, mindkét rész és mindkét bemenet | 544,4 µs | 540,4 µs |
| Legnagyobb memóriahasználat | 67,3 KiB | 50,3 KiB |
| Nem üres sorok | 38 | 19 |

A ChatGPT változata feleolyan hosszú, és negyedével kevesebb memóriát használ. A megírás ideje csak annyit mutat, ami aznap történt. Nem egyenlő feltételekkel mértem.

A futási idő viszont döntetlen. A bemenetem 2012 sorból állt, és csak 500 különböző azonosító volt benne. 500 dolgot olyan gyorsan lehet rendezni, hogy az idő nagy része a fájl beolvasására megy el.

## Mikortól számít?

A cikkhez tartozó notebook csak azt a lépést hasonlítja össze, amelyben különbözünk, egyre hosszabb, generált listákon. Ez a fenti kép.

| Különböző azonosítók | Mindet rendezni | Csak hármat megtartani |
| ---: | ---: | ---: |
| 500 | 0,05 ms | 0,03 ms |
| 50 000 | 12 ms | 2 ms |
| 200 000 | 63 ms | 11 ms |

200 000 különböző azonosítónál körülbelül ötször annyi ideig tart mindent rendezni. Ha ez naponta egyszer fut, még mindig nem számít. Ha egy weboldal minden látogatójánál, akkor igen.

## Amit magammal viszek

**Kérdezd meg, az eredmény mekkora részére van tényleg szükséged.** Ha rendezel egy listát, aztán elveszed az első hármat, a munka egy részét kidobod. Pythonban erre való a `heapq.nlargest`, a `heapq.nsmallest` és a `Counter.most_common`.

**Akkora adattal mérj, amekkora tényleg lesz.** Csak a feladvány bemenete alapján azt mondhattam volna, hogy a két megoldás egyformán jó. Csak a hosszabb listák alapján azt, hogy az enyém lassú. Mindkettő igaz, más-más adatra.

A [3. napon](/hu/blog/advent-of-code-2026-day-3/) szó sem volt döntetlenről: 38 másodperc a 0,04 ellen. Az összes nap [a sorozatban](/blog/advent-of-code-2026/) van (angolul), és [mindkét program fent van a GitHubon](https://github.com/kuefmz/aoc_2026/tree/main/day1).

<small>CPython 3.12.16-tal mérve: kilenc, egyenként 250 futásból álló kör mediánja, a Python indulása nélkül. A memória öt `tracemalloc`-kal mért futás mediánja. A hosszabb listákat külön, egy másik számítógépen mértem, ezért csak egymással hasonlítsd össze őket.</small>
