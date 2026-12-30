---
title: "Tudásgráf vagy relációs adatbázis? Indulj ki a kérdésedből"
description: "Tudásgráf vagy relációs adatbázis: világos összehasonlítás, ugyanaz a kérdés SQL-ben és SPARQL-ben, egy valódi példa a kutatásomból, és egy kérdőív, amely segít dönteni."
seoTitle: "Tudásgráf vagy relációs adatbázis?"
downloads:
  - file: "knowledge-graph-vs-relational-product-data/hu/graph-or-tables-scorecard.xlsx"
    label: "Excel-kérdőív: tíz kérdés, hogy a csapattal együtt döntsetek"
---

Válassz táblákat, hacsak meg nem tudod nevezni, mit nem oldanak meg.

Ezt úgy mondom, hogy [a doktorimat tudásgráfokról](/hu/research/) írom. Egy relációs adatbázist, például a PostgreSQL-t, könnyebb üzemeltetni, többen ismerik, és nagyon jól kezeli a kapcsolatokat. Az, hogy az adataid összefüggenek, nem ok a gráfra. Minden adat összefügg.

Egy helyzetben gondolnék korán gráfra: **ha több forrás más szavakkal írja le ugyanazokat a dolgokat, és számít a jelentés.**

## Rövid összehasonlítás

| A helyzeted | Jobb kezdet |
| --- | --- |
| Rendelések, fizetések, felhasználói fiókok | Relációs |
| A szerkezet ismert és állandó | Relációs |
| A csapatod ismeri az SQL-t | Relációs |
| Sok forrás, mindegyik a saját szavaival | Tudásgráf |
| Más szervezeteknek is érteniük kell az adataidat | Tudásgráf |
| A források ellentmondanak, és mindkét állítást meg kell őrizned | Mindkettő tudja, a gráfnak van rá szabványos módja |
| Folyton új típusú kapcsolatok jelennek meg | Tudásgráf |

## Ugyanaz a kérdés, kétszer

„Mely termékek származnak svájci márkától?”

SQL-ben ismered a táblákat, és tudod, hogyan kapcsolódnak:

```sql
SELECT p.name
FROM products p
JOIN brands b ON b.id = p.brand_id
WHERE b.country = 'CH';
```

SPARQL-ben az adatokon át vezető utat írod le:

```sparql
SELECT ?name WHERE {
  ?product ex:name ?name ;
           ex:brand ?brand .
  ?brand ex:country "CH" .
}
```

Nagyjából egyforma hosszúak. Ha ilyen kérdéseid vannak, a gráf csak egy új megtanulandó nyelvet ad.

A különbség akkor jön, amikor egy második forrás `manufacturer` néven említi, egy harmadik pedig `madeBy` néven. Tábláknál ezt az importáló kódban fordítod le, és az a tudás, hogy mi mivel azonos, ebben a kódban marad elrejtve. Gráfban leírhatod adatként: *ez a kettő ugyanazt jelenti*. Mások elolvashatják, megkérdőjelezhetik és újra felhasználhatják.

## Miért nem elég a név: egy példa a kutatásomból

2024-ben azt hasonlítottam össze, hogyan sorolja kategóriákba ugyanazokat a tudományos cikkeket két nagy tudományos gráf, az OpenAlex és az OpenAIRE. Több mint 100 000 cikk szerepelt mindkettőben.

Egy eset az egész problémát megmutatja. Az OpenAIRE-ben van egy *lasso (statistics)* kategória. Az OpenAlexben *lasso (programming language)*. A nevük alapján ez egyértelműen két különböző dolog. De amikor elolvastuk a cikkeket, a második kategóriában lévők is statisztikáról szóltak. A címke volt rossz.

Azért találtuk meg, mert nem csak a neveket hasonlítottuk össze. Azt is megnéztük, mely cikkek közösek a két kategóriában. A fenti kép ugyanezt az ellenőrzést mutatja egy kis kitalált példán. Az ellenkező eset is látszik rajta: mindkét forrás azt mondja, *python*, és egyetlen közös cikkük sincs.

**Egy tudásgráf ezt nem oldotta volna meg helyettünk.** Mindkét forrás tudásgráf. Egy gráf jó helyet ad annak, hogy leírd, mi mit jelent. Hogy igaz-e, azt továbbra is valakinek ki kell derítenie. A részletek [a publikációban](/hu/publications/assessing-skg-overlap/) vannak.

## Mibe kerül egy gráf

- A csapatod megtanulja az RDF-et, a SPARQL-t és azt, hogyan kell jelentést modellezni.
- Eggyel több rendszert üzemeltetsz, saját mentésekkel és saját gondokkal.
- Szabályok kellenek, mert egy gráf szinte mindent elfogad. Ezeket a [SHACL](/hu/blog/shacl-validation-python-rdf-data/) tudja ellenőrizni.
- Valakinek felelnie kell a szókészletért, és el kell döntenie, mikor jelent két szó ugyanazt.

Az utolsó pont nem technikai kérdés, és én ezt tisztáznám először.

## Lehet mindkettő

Nem kell az egész rendszerre egyet választanod. Ésszerű megoldás, ha a rendelések, a felhasználók és az árak a PostgreSQL-ben maradnak, és csak a jelentéshez építesz egy kis gráfot: mely kategóriák felelnek meg egymásnak, mely nevek tartoznak ugyanahhoz a dologhoz, és ki állította ezt.

Az egyik legyen a főnök. Ha ugyanazt a tényt mindkét helyen meg lehet változtatni, hamar ellentmondanak majd egymásnak. A legegyszerűbb szabály: a gráf a táblákból épül, és bármikor törölhető és újraépíthető.

## A „gráfadatbázis” és a „tudásgráf” nem ugyanaz

A **gráfadatbázis**, például a Neo4j, egy mód arra, hogy pontokként és vonalakként tárold az adatokat. Jól követi a kapcsolatok hosszú láncait. A **tudásgráf** a közös jelentésről szól: a dolgoknak globális nevük van, és a kapcsolatok úgy vannak meghatározva, hogy mások is értsék őket. Építhetsz ilyet gráfadatbázisban, RDF-tárolóban, vagy részben PostgreSQL-ben.

Ha az a kérdésed, „ki kivel áll kapcsolatban öt lépésen át?”, nézz gráfadatbázist. Ha az, hogy „ugyanarra gondolunk?”, nézz tudásgráfot.

## Próbáld ki egy hét alatt

Végy egy valódi kérdést, amely ma sok bajjal jár. Válaszold meg egyszer táblákkal, egyszer egy kis gráffal, ugyanazokkal az adatokkal. Aztán hasonlítsd össze, meddig tartott, ki tudná módosítani a csapatodban, és mi történik, ha új forrás érkezik.

Az alábbi kérdőívben tíz kérdés van, amelyet előtte a csapattal megválaszolhattok. Megmutatja, hol kezdjétek, és a beszélgetés többet ér, mint az eredmény.

Ha a forrásaid nem értenek egyet, [küldj egy példát két szóra, amelynek ugyanazt kellene jelentenie](/hu/contact/#project-request). Ez a kedvenc problématípusom.
