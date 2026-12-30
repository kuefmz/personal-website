---
title: "Az én kódom 38 másodpercig futott, a ChatGPT-é 0,04-ig. Egyetlen szón múlt"
description: "Advent of Code 2026, 3. nap: miért lett a Python-megoldásom egy halmaz helyett használt listától körülbelül 1000-szer lassabb, mint a ChatGPT-é, és hogyan találod meg ezt a saját kódodban."
seoTitle: "Advent of Code 2026, 3. nap: lista vagy halmaz"
---

Az Advent of Code 2026 harmadik napján az én megoldásom és a ChatGPT-é ugyanazt a választ adta. Az enyémnek 37,9 másodperc kellett. A ChatGPT-ének 35,5 ezredmásodperc, vagyis körülbelül 1000-szer gyorsabb volt.

A különbség nagy része egyetlen, könnyen elsikló döntésből jön: én **listában** tároltam a fákat, a ChatGPT **halmazban** (set).

*Ez a cikk elmagyarázza, hogyan oldottuk meg a feladványt. Ha még magad szeretnéd megoldani, előbb azt csináld.*

## A feladvány

Kapsz egy térképet egy erdőről, és megszámolod azokat a négyzeteket, amelyeknek mind a négy sarkán fa áll. Az 1. részben a négyzetek egyenesen állnak. A 2. részben el is lehetnek forgatva.

Az én térképem 141 × 141 mezőből állt, 1401 fával.

## Ugyanaz az ötlet, kétszer

A 2. részhez mindkettőnknek ugyanaz jutott eszébe. Végy két fát a négyzet egyik oldalának, fordítsd el ezt az oldalt 90 fokkal, és tudod, hol kell lennie a másik két saroknak. Aztán nézd meg, állnak-e ott fák.

Ennél az ellenőrzésnél csúszik el a dolog:

```python
if corner in trees:
```

Ez a sor mindkét programban ugyanúgy néz ki. De ha a `trees` egy lista, a Python az első fánál kezdi, és egyesével hasonlítja össze őket, amíg meg nem találja a sarkot, vagy a végére nem ér. 1401 fánál ez akár 1401 összehasonlítás. Ha a `trees` egy halmaz, a Python egyenesen a jó helyre megy, akárhány fa van.

Egyetlen alkalommal sosem vennéd észre. De ez a sor minden fapárra lefut, és 1401 fa majdnem kétmillió párt ad.

A próba: ha csak ezt az egy szót változtatom meg, a programom 69 másodperc helyett 0,9 alatt találja meg ugyanazokat a négyzeteket. Mindkét időt egy másik, lassabb számítógépen mértem, mint az alábbi táblázatot. A ChatGPT-hez képest maradó különbség a következő eltérésből jön.

## Így nő

A fenti kép ugyanazt a keresést mutatja kétszer, generált erdőkön, egyszer listával és egyszer halmazzal. Ha kétszer annyi a fa, a halmazos változat körülbelül négyszer annyi ideig fut. A listás ennél is gyorsabban romlik, mert több az ellenőrzés, **és** mindegyik lassabb.

Ezért élik túl az ilyen kódok a tesztelést. 50 fával mindkettő azonnal kész.

## A következő különbség: minden négyzetet egyszer számolni

Egy négyzetnek négy sarka van, tehát bármelyik oldala felől meg lehet találni. Az én programom többször is megtalálhatta, és a kész négyzeteket egy halmazban tartottam, hogy eltűnjenek az ismétlődések.

A ChatGPT inkább szabályt hozott: egy négyzetet csak a legfelső sarkából szabad megtalálni. Így nincs mit törölni, és nincs mit megjegyezni. Az 1. résznél még tovább ment, és a térkép minden sorát egyetlen nagy számként tárolta, így egy művelet két teljes sort hasonlít össze.

## A számok

| | Én | ChatGPT |
| --- | ---: | ---: |
| Futási idő, mindkét rész és mindkét bemenet | 37,9 s | 35,5 ms |
| Legnagyobb memóriahasználat | 479,4 KiB | 208,0 KiB |
| Nem üres sorok | 68 | 32 |

## Keresd meg ezt a saját kódodban

Keress rá az `in` szóra egy cikluson belül, és nézd meg, mi áll tőle jobbra. Ha egy lista, amely néhány tucat elemnél hosszabb, és csak azt kérdezed, benne van-e valami, írd ezt egyszer a ciklus elé:

```python
trees = set(trees)
```

Az elemeknek hashelhetőnek kell lenniük, ezért a tuple működik, a lista nem. A halmaz pedig elfelejti a sorrendet és az ismétlődéseket, úgyhogy ha ezekre szükséged van, tartsd meg a listát is.

Ez nem csak feladványoknál fordul elő. A „benne van már ez az ügyfél az importban?” vagy a „láttuk már ezt a számlaszámot?” ugyanaz a kódsor, a te adataiddal.

[Mindkét program fent van a GitHubon](https://github.com/kuefmz/aoc_2026/tree/main/day3), a többi nap pedig [a sorozatban](/blog/advent-of-code-2026/) (angolul). Van egy szkripted, amely hónapról hónapra lassabb? [Írd meg, mit csinál](/hu/contact/#project-request).

<small>CPython 3.12.16-tal mérve, a Python indulása nélkül: az én programom egy futása, és a ChatGPT-é öt futásának mediánja. A memóriát külön mértem `tracemalloc`-kal.</small>
