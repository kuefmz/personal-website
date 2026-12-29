---
title: "Systeme für RAG und Dokumentenverarbeitung"
description: "Architektur für OCR, PDF-Verarbeitung, Prüfung, Retrieval-Augmented Generation und menschliche Kontrolle bei komplexen Dokumenten."
status: "Angewandter Schwerpunkt"
---

Arbeitsabläufe mit vielen Dokumenten brauchen mehr als einen Prompt für ein Sprachmodell. PDFs enthalten gescannte Seiten, Tabellen, uneinheitliche Layouts, fehlende Felder und Fachbegriffe. Ein verlässliches System verbindet OCR, deterministische Extraktion, Prüfung, Retrieval und menschliche Kontrolle.

## Problem

Teams möchten grosse Dokumentensammlungen durchsuchen, zusammenfassen oder in strukturierte Daten verwandeln. RAG erleichtert das Erkunden. Strenge Abläufe brauchen trotzdem Nachvollziehbarkeit, Prüfung gegen ein Schema und einen klaren Umgang mit unsicheren Ergebnissen.

## Meine Rolle

Diese Seite fasst die öffentliche, nicht vertrauliche Architektur zusammen, mit der ich an solche Systeme herangehe: Datenfluss entwerfen, Grenzen von Extraktion und Retrieval festlegen, Ergebnisse prüfen und das System für künftige Dokumentarten wartbar halten.

## Vorgehen

- PDFs einlesen und Metadaten vereinheitlichen.
- Je nach Qualität OCR oder Textextraktion anwenden.
- Inhalte so aufteilen, dass der nützliche Zusammenhang erhalten bleibt.
- Retrieval-Augmented Generation für Fragen, Zusammenfassungen oder unterstützte Prüfung einsetzen.
- Pflichtfelder, Formate und Geschäftsregeln deterministisch prüfen.
- Daten zusammen mit Links zu den Belegen speichern, damit man sieht, woher eine Antwort stammt.

## Technologien

Der Stack hängt vom Fall ab. Oft passen Python, OCR-Engines, Retrieval im Stil von LlamaIndex, LLM-APIs oder lokale Modelle, MongoDB oder relationale Datenbanken, Docker und CI/CD.

## Passende Anleitungen (englisch)

- [PDF-Verarbeitung mit Python](/blog/pdf-document-processing-python-pipeline/)
- [PDFs abfragen mit LlamaIndex](/blog/llamaindex-for-pdf-processing/)
- [Abschnitte aus PDFs zuverlässig auslesen](/blog/pdf-section-extraction-missing-headings/)

## Was ich gelernt habe

RAG nützt am meisten als Teil einer grösseren Architektur. Die harte Arbeit liegt meist in Datenqualität, Evaluation und Überwachung, und darin, dass Menschen ein Ergebnis anzweifeln oder korrigieren können.
