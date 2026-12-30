---
title: "88 % richtig, die Hälfte der Rechnungen unbrauchbar: PDF-Extraktion messen"
description: "Wie du die Genauigkeit einer PDF-Extraktion in Python misst: falsche, fehlende und erfundene Werte zählen und dann, wie viele Dokumente ohne Menschen durchkommen. Mit Code und Excel-Auswertung."
seoTitle: "Genauigkeit der PDF-Extraktion messen, mit Python"
downloads:
  - file: "evaluate-pdf-extraction-accuracy-python/de/pdf-extraction-scorecard.xlsx"
    label: "Excel-Auswertung: Werte einfügen und sehen, welches Feld versagt"
---

Stell dir ein Werkzeug vor, das deine Rechnungen liest und bei 88 % der Werte richtig liegt. Würdest du es allein arbeiten lassen?

Im Beispiel oben bedeuten 88 %, dass die **Hälfte** der Rechnungen einen Fehler enthält. Vier Fehler bei 32 Werten klingen harmlos, aber sie stecken in vier von acht Dokumenten, und jemand muss herausfinden, in welchen vier.

Darum würde ich ein solches Werkzeug nie nach einer einzigen Zahl beurteilen. Hier steht, was du stattdessen misst, mit Code zum Ausführen.

## Beginne mit 20 echten Dokumenten und einem Menschen

Du kannst keine Genauigkeit messen, wenn du die richtigen Antworten nicht kennst. Also tippt sie zuerst ein Mensch ein, **bevor** er sieht, was das Werkzeug gefunden hat. Sonst stimmt er ihm zu schnell zu.

Wähle die Dokumente so, dass sie verschieden sind:

- eines von jedem wichtigen Lieferanten oder Formular;
- einige Scans, auch schiefe;
- ein paar, bei denen ein Wert fehlt;
- die, über die sich dein Team jetzt schon beklagt.

Zwanzig solche verraten dir mehr als 200 Rechnungen vom selben Lieferanten.

## Drei Arten von Fehlern

| | Richtiger Wert | Das Werkzeug sagt | Was es dich kostet |
| --- | --- | --- | --- |
| Falsch | 20.00 | 21.00 | Du bezahlst den falschen Betrag, und niemand merkt es |
| Verpasst | 20.00 | nichts | Jemand muss den Wert eintippen |
| Erfunden | nichts | 2026-01-10 | Ein Wert kommt in dein System, der nie auf der Seite stand |

«Verpasst» ist lästig. «Falsch» und «erfunden» sind gefährlich, weil sie genau wie richtige Werte aussehen. Ein Werkzeug, das zugibt, nichts gefunden zu haben, kann besser sein als eines, das immer antwortet.

Das beschreiben auch die zwei üblichen Masse. **Precision** fragt: Wenn mir das Werkzeug einen Wert gibt, kann ich ihm trauen? **Recall** fragt: Wie viele der Werte hat es gefunden?

## Entscheide, was als gleich gilt

Ist `12.5` dasselbe wie `12.50`? Bei einem Betrag ja. Ist `001` dasselbe wie `1`? Bei einer Rechnungsnummer nein.

Schreib diese Regeln für jedes Feld auf und halte sie streng. Wenn du vor dem Vergleich alle Punkte, Striche und Nullen entfernst, bekommt dein Werkzeug eine bessere Note, ohne besser zu werden. Und nimm für Zahlen nie «zu 90 % ähnlich»: 1200 und 7200 sind sich sehr ähnlich.

## Das Programm zum Auswerten

Dieses Programm vergleicht einen Wert pro Feld. Ein falscher Wert zählt doppelt, weil eine falsche Antwort gegeben **und** die richtige verpasst wurde. Speichere es als `score_fields.py` und starte es mit `python score_fields.py`.

```python
from decimal import Decimal, InvalidOperation


def normalize(field, value):
    if value is None or str(value).strip() == "":
        return None
    text = " ".join(str(value).split())
    if field == "total":
        try:
            amount = Decimal(text)
        except InvalidOperation:
            return ("invalid_amount", text)
        if not amount.is_finite():
            return ("invalid_amount", text)
        return amount
    return text


def score(labels, predictions, fields):
    if set(predictions) - set(labels):
        raise ValueError("predictions contain unknown document IDs")
    results = {}
    for field in fields:
        tp = fp = fn = 0
        for doc_id, expected in labels.items():
            if field not in expected:
                raise ValueError("label must specify each field, including None")
            gold = normalize(field, expected[field])
            actual = normalize(field, predictions.get(doc_id, {}).get(field))
            if gold is not None and actual == gold:
                tp += 1
            else:
                fp += int(actual is not None)
                fn += int(gold is not None)
        results[field] = {
            "tp": tp, "fp": fp, "fn": fn,
            "precision": tp / (tp + fp) if tp + fp else None,
            "recall": tp / (tp + fn) if tp + fn else None,
        }
    return results


if __name__ == "__main__":
    labels = {
        "a": {"invoice_id": "001", "total": "12.50"},
        "b": {"invoice_id": "002", "total": "20.00"},
    }
    predictions = {
        "a": {"invoice_id": "001", "total": "12.5"},
        "b": {"invoice_id": "002", "total": "21.00"},
    }
    result = score(labels, predictions, ["invoice_id", "total"])
    assert result["total"]["precision"] == 0.5
    assert result["total"]["recall"] == 0.5
    assert result["invoice_id"]["recall"] == 1.0
    print(result)
```

Die Beträge müssen schon einen Punkt und kein Tausendertrennzeichen haben. `1,234` ist in einem Land eintausend und in einem anderen etwas mehr als eins, also löse das vor dem Vergleich.

## Die Zahl für deine Chefin oder deinen Chef

Werte pro Feld sagen beim Entwickeln, was zu reparieren ist. Für alle anderen zählt eine Frage: **Wie viele Dokumente kommen ohne Menschen durch?**

Ein Dokument zählt nur, wenn jedes Feld darin stimmt. Im Beispiel ist die Rechnungsnummer bei allen acht richtig, Total und Fälligkeitsdatum bei je sechs von acht. Zusammen sind nur vier der acht Rechnungen vollständig.

Diese Zahl sagt dir auch, was das Werkzeug wert ist. Wenn die Hälfte der Dokumente immer noch einen Menschen braucht, sparst du weniger als die Hälfte der Arbeit, denn auch das Prüfen braucht Zeit.

## Lass es «Ich bin nicht sicher» sagen

Am besten verbesserst du das oft nicht mit einem besseren Modell, sondern mit einer einfachen Prüfung. Wenn die Zeilen einer Rechnung zusammen nicht das Total ergeben, geht sie an einen Menschen. Jetzt hast du zwei Gruppen: automatisch angenommen und an jemanden geschickt.

Miss die erste Gruppe für sich. Die Fehler darin wird niemand sehen. Wie solche Prüfungen funktionieren, steht im [Artikel über die Verarbeitung von PDFs](/de/blog/pdf-document-processing-python-pipeline/).

## Behalte den Test

Speichere die Dokumente, die richtigen Werte und die Ergebnisse. Wenn du das Werkzeug, das Modell oder die Einstellungen änderst, mach denselben Test noch einmal. Leg ein paar Dokumente beiseite, die du beim Verbessern nie benutzt. Sonst hast du am Ende ein Werkzeug, das genau diese zwanzig hervorragend liest.

## Probier es ohne Code

Die Excel-Auswertung unten macht das alles. Du fügst die richtigen Werte neben den extrahierten ein, und sie zeigt, welches Feld versagt und wie viele Dokumente bereit sind.

Möchtest du wissen, was mit deinen eigenen Dokumenten möglich ist? [Beschreib eines davon und die Werte, die du brauchst](/de/contact/#project-request). Bitte schick keine vertraulichen Dateien über das Formular.
