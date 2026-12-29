---
title: "Orgelia"
description: "Eine mehrsprachige Plattform, um Produkte und Shops zu entdecken und zu vergleichen, mit strukturierten Katalogdaten, Karten und eigener Datenpipeline."
status: "Aktives Produkt"
previewImageAlt: "Screenshot der Startseite von Orgelia"
---

Orgelia ist eine mehrsprachige Plattform, auf der man intime Produkte und Shops entdecken und vergleichen kann. Zur öffentlichen Website gehört eine eigene Datenpipeline, die Katalogdaten sammelt, vereinheitlicht, anreichert, prüft, zuordnet und lädt.

## Hintergrund

Produkte zu vergleichen wird schwierig, wenn derselbe Artikel in verschiedenen Shops andere Namen, Sprachen, Beschreibungen, Varianten und Nummern hat. Bei der Suche nach Shops kommt noch etwas dazu: Standorte, Länder, Kartendaten und Angaben zum Geschäft müssen stimmig bleiben, während die Plattform wächst.

## Meine Rolle

Ich habe Produktarchitektur, Frontend, Katalogpipeline, Analytics und die Automatisierung dazu entworfen und entwickelt. Ebenso die Scraper und die Vereinheitlichung, die aus Daten einzelner Shops ein gemeinsames Katalogmodell macht.

## Technische Herausforderungen

- Das Scraping einzelner Quellen vom geprüften Katalog der Anwendung trennen.
- Produkt- und Shopdaten über Länder und Sprachen hinweg vereinheitlichen.
- Rohdaten aufbewahren, damit jede Umwandlung nachvollziehbar bleibt.
- Produkte vorsichtig zuordnen, wenn Namen und Beschreibungen abweichen.
- Geänderte Schemas, Umleitungen nach Sprache, fehlende Felder und Fehler der Scraper erkennen.
- Die Identität eines Produkts von Angeboten und Preisen einzelner Shops trennen.

## Datenpipeline

Die Pipeline arbeitet in Stufen: scrapen, vereinheitlichen, anreichern, prüfen, zuordnen und laden. JSONL dient als beständiges Zwischenformat, bevor geprüfte Datensätze in PostgreSQL landen.

## Passende Artikel (englisch)

- [Architektur einer Vergleichsplattform für mehrere Länder](/blog/orgelia-product-comparison-platform-architecture/)
- [Aufbau einer Datenpipeline für den Onlinehandel](/blog/ecommerce-data-pipeline-scrape-normalize-enrich/)
- [Produkte über Shops und Sprachen hinweg zuordnen](/blog/ecommerce-product-matching-across-stores-languages/)
- [Zuverlässiges Web Scraping im Onlinehandel](/blog/reliable-ecommerce-web-scraping-schema-drift/)
- [Katalogpipelines von JSONL nach PostgreSQL](/blog/jsonl-postgresql-catalog-data-pipeline/)
