---
title: "PDF-Plattform: ein PDF-Editor im Browser"
description: "Ein Rundgang durch einen PDF-Editor mit React: Seiten auswählen, zusammenfügen, drehen und sichtbar unterschreiben, mit klaren Grenzen für die Extraktion."
publishedAt: "2026-11-16T09:00:00+01:00"
status: "Öffentliche Webanwendung"
previewImageAlt: "Screenshot des PDF-Editors"
---

Dieses Projekt ist ein PDF-Editor im Browser. Der öffentliche Quellcode kann Seiten auswählen, Seiten aus mehreren Dateien zusammenfügen, Seiten drehen und sichtbare Unterschriften oder Texte darüberlegen. Standardmässig läuft er als statische React-Anwendung. Ausgewählte Dateien werden beim Bearbeiten im Browser verarbeitet.

Der folgende Rundgang richtet sich nach dem öffentlichen Code. Er beschreibt, wofür der Code gedacht ist, und behauptet keine gemessene Genauigkeit, Kapazität, Zeitersparnis oder Kundenergebnisse.

## Welchen Ablauf die Oberfläche unterstützt

Stell dir vor, jemand stellt Unterlagen aus zwei PDFs zusammen: Dateien auswählen, Vorschau ansehen, Seiten behalten, eine Seite drehen, eine sichtbare Ergänzung anbringen und das Ergebnis herunterladen. Das ist ein Beispiel für die vorhandenen Funktionen.

Entscheidend ist das fertige PDF. Reihenfolge, Drehung und Position der Ergänzungen müssen den Export überstehen. Auch wenn vor dem Herunterladen alles richtig aussieht, muss die erzeugte Datei geprüft werden.

## Mein öffentlicher Beitrag und die Belege

Die Anwendung liegt in meinem [Repository process_pdfs](https://github.com/kuefmz/process_pdfs). Es ist der Beleg für die hier beschriebene Umsetzung. Der [geprüfte Stand des Codes](https://github.com/kuefmz/process_pdfs/tree/f1b6e54c9a7cebee5d73092484fae75bf369a370) hält die Version fest. Das README erklärt den Betrieb im Browser; Oberfläche und Export stehen in `src/pages/Home.jsx`.

| Öffentliches Material | Was es belegt |
| --- | --- |
| README | Die geplanten Funktionen und den statischen Betrieb |
| package.json | React, Vite, pdf-lib und PDF.js als Abhängigkeiten |
| src/pages/Home.jsx | Laden, Vorschau, ausgewählte Seiten, Ergänzungen und Export |
| Projekt-Website | Eine Oberfläche, die man unabhängig vom Code ansehen kann |

Der Quellcode belegt eine Umsetzung, die man prüfen kann. Er belegt nicht, dass sie mit jedem PDF funktioniert, und ist keine Zusage für den Betrieb.

## Wie der Export entsteht

Die Oberfläche lädt die ausgewählten PDFs und merkt sich zu jeder Seite die Ursprungsdatei, die Seitennummer und die Drehung. PDF.js liefert die Vorschau. Beim Export erzeugt der Code mit pdf-lib ein neues Dokument und kopiert die ausgewählten Seiten hinein.

Dabei werden Drehungen angewendet und sichtbare Ergänzungen gezeichnet. Danach wird das Dokument zum Herunterladen gespeichert. Wichtig ist, die Positionen der Vorschau in PDF-Koordinaten umzurechnen, weil eine Drehung verändert, wohin eine Ergänzung gehört.

Das README erwähnt auch ein Backend für fortgeschrittene Nutzung. Der statische Betrieb braucht und benutzt es laut README nicht. Für diese Fallstudie zählt der Weg im Browser.

## Grenzen, die man kennen sollte

Eine sichtbare Unterschrift setzt ein Zeichen auf die Seite. Der hier beschriebene Ablauf ist keine digitale Signatur mit Zertifikat und prüft nicht, ob ein Dokument echt ist.

Der Code zeigt auch kein Modell zur Extraktion von Feldern, keine OCR-Evaluation, keine Prüfwarteschlange und keine Anbindung an ein Geschäftssystem. Das alles braucht eine eigene Umsetzung und eigene Belege. Meine [Seite zur Architektur der Dokumentenverarbeitung](/de/projects/rag-document-processing/) behandelt solche Abläufe.

## Wie ich eine Übergabe prüfen würde

Eine wiederholbare Abnahme nutzt erlaubte Beispieldateien mit deutlich beschrifteten Seiten. Seiten aus beiden Dateien zusammenfügen, eine entfernen, eine drehen, eine Ergänzung anbringen und das Ergebnis in einem anderen Programm öffnen. Seitenzahl, Reihenfolge, Ausrichtung und Position mit dem erwarteten Ergebnis vergleichen.

Weitere Dateien sollten grössere Formate, ungewöhnliche Drehungen und die Dokumente enthalten, die das Team wirklich benutzt. Nicht unterstützte Dateien und Fehler festhalten. Das sind Vorschläge für eine Abnahme, keine Ergebnisse eines Tests auf dieser Seite.

## Vom Bearbeiten zu strukturierten Daten

Ein Dokument zu bearbeiten und seinen Inhalt in Geschäftsdaten zu verwandeln sind verschiedene Aufgaben. Für die Extraktion beginnt man mit den nötigen Feldern, der Vielfalt der Quellen, den Prüfregeln und den Entscheidungen, die Menschen treffen. Das [künstliche Beispiel zur Extraktion (englisch)](/examples/pdf-extraction/) zeigt eine Abschrift, absichtlich falsche Vorhersagen und das geprüfte Ergebnis. Der [Umfang eines Pilotprojekts (englisch)](/work-with-me/pdf-automation/) erklärt, wie man so etwas an einer vereinbarten Stichprobe bewertet.

Wenn dein Team einen Ablauf für Dokumente braucht, beschreib, was ankommt, was damit passiert und welches Ergebnis übergeben werden soll.

<a class="button button-primary" href="/de/contact/#project-request" data-analytics-event="cta_click" data-analytics-cta-id="pdf_case_contact" data-analytics-location="project_end">Einen ähnlichen Ablauf besprechen</a>
