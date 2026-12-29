---
title: "Orgelia"
description: "Többnyelvű felület termékek és boltok felfedezéséhez és összehasonlításához, strukturált katalógusadatokkal, térképpel és saját adatfolyamattal."
status: "Aktív termék"
previewImageAlt: "Képernyőkép az Orgelia kezdőlapjáról"
---

Az Orgelia többnyelvű felület, ahol intim termékeket és boltokat lehet felfedezni és összehasonlítani. A nyilvános oldalhoz külön adatfolyamat tartozik, amely összegyűjti, egységesíti, kiegészíti, ellenőrzi, párosítja és betölti a katalógusadatokat.

## Háttér

A termékek összehasonlítása nehéz, ha ugyanaz a cikk más-más néven, nyelven, leírással, változatban és azonosítóval szerepel a boltokban. A boltkereső még egy réteget ad hozzá: a helyszíneknek, országoknak, térképadatoknak és céginformációknak a felület növekedése közben is összhangban kell maradniuk.

## Az én szerepem

Én terveztem és fejlesztettem a termék architektúráját, a frontendet, a katalógus adatfolyamát, az analitikát és a hozzájuk tartozó automatizálást. Az adatgyűjtőkön és az egységesítésen is dolgoztam, amely az egyes boltok adataiból közös katalógusmodellt készít.

## Technikai kihívások

- Az egyes forrásokhoz kötött adatgyűjtés elválasztása az ellenőrzött katalógustól.
- Különböző országok és nyelvek termék- és boltadatainak egységesítése.
- A nyers adatok megőrzése, hogy minden átalakítás megismételhető legyen.
- Óvatos termékpárosítás, ha a nevek és leírások eltérnek.
- A megváltozott sémák, nyelvi átirányítások, hiányzó mezők és adatgyűjtési hibák felismerése.
- A termék azonosságának elválasztása az egyes boltok ajánlataitól és áraitól.

## Adatfolyamat

Az adatfolyamat lépései: gyűjtés, egységesítés, kiegészítés, ellenőrzés, párosítás és betöltés. A JSONL tartós köztes formátum, mielőtt az ellenőrzött rekordok a PostgreSQL-be kerülnek.

## Kapcsolódó cikkek (angolul)

- [Egy többországos termék-összehasonlító architektúrája](/blog/orgelia-product-comparison-platform-architecture/)
- [Webáruházas adatfolyamat tervezése](/blog/ecommerce-data-pipeline-scrape-normalize-enrich/)
- [Termékek párosítása boltok és nyelvek között](/blog/ecommerce-product-matching-across-stores-languages/)
- [Megbízható adatgyűjtés webáruházakból](/blog/reliable-ecommerce-web-scraping-schema-drift/)
- [Katalógus-adatfolyamat JSONL-ből PostgreSQL-be](/blog/jsonl-postgresql-catalog-data-pipeline/)
