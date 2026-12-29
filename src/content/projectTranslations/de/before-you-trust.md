---
title: "Before You Trust"
description: "Ein Recherchewerkzeug für das öffentliche Web: Erst die richtige Person oder Firma auswählen, dann die Fundstellen mit Quellen prüfen."
status: "Live-Produkt"
previewImageAlt: "Screenshot der Startseite von Before You Trust"
---

Before You Trust hilft dabei, öffentlich zugängliche Informationen zu prüfen, bevor man jemandem vertraut. Suche, Auswahl der gemeinten Identität und Sichtung der Belege sind getrennt, statt alles in eine einzige undurchsichtige Bewertung zu pressen.

## Hintergrund

Die Suche nach Namen im öffentlichen Web ist unübersichtlich. Mehrere Menschen können gleich heissen, Suchmaschinen liefern mehrdeutige Treffer, und ein System wirkt schnell sicherer, als es ist, wenn es Identitäten nachlässig zuordnet.

## Meine Rolle

Ich habe Produktablauf, Suchinfrastruktur, Darstellung der Belege, Datenschutz, Deployment, Analytics und die Website dazu entworfen und umgesetzt.

## Vorgehen

- Öffentliche Quellen über eine selbst betriebene Suche durchsuchen.
- Vor jedem Bericht ausdrücklich bestätigen lassen, welche Identität gemeint ist.
- Links zu den Quellen behalten, damit Funde überprüfbar bleiben.
- Keine vereinfachte, allgemeingültige Vertrauensnote als Tatsache darstellen.
- Suchergebnisse nur vorübergehend halten, statt dauerhafte Profile anzulegen.
- Einen manuellen Rechercheweg anbieten, wenn die automatische Zuordnung unsicher ist.

## Infrastruktur

Das Projekt nutzt SearXNG und YaCy hinter einer Webanwendung; AWS EC2 und Caddy tragen den öffentlichen Dienst. Dazu kommen Analytics, SEO-Dateien und ein optionaler Versand der Berichte.

## Passende Artikel

- [Before You Trust: Suche im öffentlichen Web, bei der Belege zuerst kommen (englisch)](/blog/building-before-you-trust-evidence-first-search/)
