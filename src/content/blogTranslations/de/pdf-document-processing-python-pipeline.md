---
title: "PDFs verarbeiten mit Python: Vom PDF-Stapel zu Daten, denen du traust"
description: "Wie du PDFs in Python verarbeitest: Seite für Seite Text lesen oder OCR nutzen, Felder herausholen, nachrechnen und zweifelhafte Dokumente an einen Menschen geben."
seoTitle: "PDF-Verarbeitung mit Python, Schritt für Schritt"
downloads:
  - file: "pdf-document-processing-python-pipeline/example-invoices.pdf"
    label: "Das Beispiel-PDF mit den drei Rechnungen (auf Englisch)"
---

Text aus einem PDF zu holen, braucht drei Zeilen Python. Daten zu bekommen, die du ungesehen in die Buchhaltung übernehmen kannst, ist eine andere Aufgabe.

Der Unterschied ist, was passiert, wenn etwas nicht stimmt: Eine Seite ist ein Scan, zwei Ziffern sind vertauscht, ein Lieferant ändert das Layout. Dieser Artikel zeigt, wie ich das bauen würde, mit einem kleinen Beispiel zum Ausführen.

## Das Beispiel: eine Datei, drei Rechnungen

Das Notebook erstellt ein PDF mit drei Seiten und liest es. Das kommt heraus:

| Seite | Was es ist | Was das Programm macht |
| ---: | --- | --- |
| 1 | Eine Rechnung mit Text | Nimmt sie an: 120.00 + 80.50 ist 200.50 |
| 2 | Die gleiche Art Rechnung, als Bild | Findet keinen Text und schickt die Seite zur OCR |
| 3 | Eine Rechnung mit falschem Total | Liest 354.00 perfekt und stoppt, weil die Zeilen 345.00 ergeben |

Seite 3 ist die wichtige. Das Programm hat beim Lesen keinen Fehler gemacht. Ein besseres Modell hätte nicht geholfen. Nur die Prüfung hat es gefunden.

## Schritt 1: Entscheide für jede Seite, nicht für jede Datei

Ein PDF kann Text enthalten, Bilder von Text oder beides. Hat jemand eine Seite in einen digitalen Vertrag hineingescannt, dann ist eine Entscheidung für die ganze Datei für einen Teil davon falsch.

```python
def needs_ocr(page):
    return len(page.get_text().strip()) < 20 and bool(page.get_images())
```

Lies den Text, wo es Text gibt. Das ist schneller als OCR und verwechselt keine 1 mit einer 7. Nutze OCR nur dort, wo du musst. Die Grenze von 20 Zeichen ist ein Startwert, also probier sie mit deinen eigenen Dateien aus. Manche Scanner fügen auch eine unsichtbare Textebene voller Fehler hinzu, schau dir davon ein paar von Hand an.

Dieses Beispiel nutzt [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/recipes-text.html). Prüf die Lizenz, bevor du es in einem kommerziellen Produkt einsetzt. [pypdf](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) ist eine Alternative zum Lesen von Text.

## Schritt 2: Beginne mit einfachen Regeln

Wenn du weisst, was du suchst, brauchst du oft kein Sprachmodell:

```python
total = re.search(r"Total\s+CHF ([\d.]+)", text)
```

So eine Regel kostet nichts, liefert jedes Mal dasselbe Ergebnis, und du siehst, warum sie versagt hat. Sie funktioniert gut, wenn sich die Dokumente ähnlich sehen.

Hat jeder Lieferant ein anderes Layout oder steckt die Information in einem Satz, dann ist ein Modell das bessere Werkzeug. Du kannst beides nutzen: Regeln für die zehn Lieferanten, die die meisten Rechnungen schicken, und ein Modell für den Rest. Was danach kommt, bleibt gleich.

## Schritt 3: Prüfe jeden Wert, als hätte ihn eine fremde Person eingetippt

Dieser Schritt macht aus extrahiertem Text Daten, denen du trauen kannst. Gute Prüfungen nutzen etwas, das im Dokument zweimal steht:

- Ergeben die Zeilen zusammen das Total?
- Ist die Mehrwertsteuer der richtige Prozentsatz vom Betrag?
- Liegt das Fälligkeitsdatum nach dem Rechnungsdatum?
- Stimmt die Prüfziffer der IBAN?
- Kennen wir diesen Lieferanten, und ist diese Rechnungsnummer neu?

Nichts davon braucht KI. Und es funktioniert für Werte aus einer Regel, aus OCR und aus einem Modell gleich gut.

## Schritt 4: Merk dir, woher jeder Wert kommt

Speichere neben jedem Wert die Seitenzahl und das Stück Text. Wenn jemand fragt «Woher kommt diese 354.00?», soll die Antwort in Sekunden da sein, ohne Suche in einer Datei mit 40 Seiten.

Das macht auch Schritt 5 viel schneller.

## Schritt 5: Gib die zweifelhaften an einen Menschen, und mach es ihm leicht

Kein Werkzeug liest alles richtig. Die Frage ist, ob es dir sagt, wenn es nicht geklappt hat.

Zeig dem Menschen den Wert, den Grund («die Zeilen ergeben 345.00») und die Stelle auf der Seite. Er korrigiert eine Zahl und macht weiter. Er sollte nicht das ganze Dokument noch einmal lesen müssen, denn dann hast du nichts gespart.

Behalte diese Korrekturen. Bessere Testdaten bekommst du nie.

## Schritt 6: Beobachte, was sich ändert

Zähl jede Woche, wie viele Seiten zur OCR gingen, wie viele Dokumente eine Prüfung nicht bestanden haben und wie viele bei einem Menschen gelandet sind. Springt eine dieser Zahlen, dann hat wahrscheinlich ein Lieferant seine Rechnung geändert. Das möchtest du von deinen Zahlen erfahren und nicht aus der Buchhaltung.

Wie du misst, ob die Werte stimmen, steht in [einem eigenen Artikel mit Excel-Auswertung](/de/blog/evaluate-pdf-extraction-accuracy-python/).

## Und wo passt ein Chatbot hin?

Wenn man Fragen stellen möchte wie «Welche Verträge laufen nächstes Jahr aus?», dann hilft eine Suche mit einem Sprachmodell. Ich erkläre sie im [Artikel über LlamaIndex](/blog/llamaindex-for-pdf-processing/) (auf Englisch). Bei Werten, die in ein anderes System gehen, würde ich bei den Schritten oben bleiben. Eine Zahl kannst du testen. Bei einem Absatz ist das schwieriger.

## Beginne mit einer Art von Dokument

Nimm das Dokument, das dein Team am meisten Zeit kostet. Sammle zwanzig davon, schreib die fünf Werte auf, die du brauchst, und bau eine Prüfung ein. Das ist ein kleines Projekt, und es zeigt dir schnell, ob sich mehr lohnt.

Ich habe PDF-Verarbeitung für Geschäftsdokumente im produktiven Einsatz gebaut, mehr dazu steht auf [der Projektseite](/de/projects/pdf-processing-platform/). Wenn in deiner Firma jemand Zahlen von Hand aus PDFs abtippt, [erzähl mir, um welches Dokument es geht](/de/contact/#project-request).
