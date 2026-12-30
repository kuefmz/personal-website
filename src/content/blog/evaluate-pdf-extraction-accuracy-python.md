---
title: "88% Correct, Half the Invoices Unusable: How to Measure PDF Extraction"
description: "How to measure PDF extraction accuracy in Python: count wrong, missed and made-up values, then count how many documents need no person. With code and an Excel scorecard."
seoTitle: "How to Measure PDF Extraction Accuracy"
publishedAt: 2026-10-12
updatedAt: 2026-12-30
tags: ["PDF Processing", "Python", "OCR", "Evaluation", "Document AI"]
category: "Document AI"
draft: false
downloads:
  - file: "evaluate-pdf-extraction-accuracy-python/pdf-extraction-scorecard.xlsx"
    label: "Excel scorecard: paste your values and see which field fails"
---

Imagine a tool that reads your invoices and gets 88% of the values right. Would you let it work alone?

In the example above, 88% means that **half** of the invoices contain a mistake. Four errors in 32 values sound harmless, but they sit in four different documents out of eight, and somebody has to find out which four.

That's why I would never judge an extraction tool by one number. Here is what to measure instead, with code you can run.

## Start with 20 real documents and a person

You can't measure accuracy without knowing the right answers. So a person types them in first, **before** looking at what the tool found. Otherwise they will agree with it too easily.

Choose the documents for how different they are:

- one from each important supplier or form;
- some scans, also crooked ones;
- a few with a missing value;
- the ones your team already complains about.

Twenty like these tell you more than 200 invoices from the same supplier.

## Three kinds of mistakes

| | Correct value | The tool says | What it costs you |
| --- | --- | --- | --- |
| Wrong | 20.00 | 21.00 | You pay the wrong amount, and nobody notices |
| Missed | 20.00 | nothing | Somebody has to type it in |
| Made up | nothing | 2026-01-10 | A value enters your system that was never on the page |

"Missed" is annoying. "Wrong" and "made up" are dangerous, because they look exactly like correct values. A tool that admits it found nothing can be better than one that always answers.

This is what the two usual measures describe. **Precision** asks: if the tool gives me a value, can I trust it? **Recall** asks: how many of the values did it find?

## Decide what counts as equal

Is `12.5` the same as `12.50`? For an amount, yes. Is `001` the same as `1`? For an invoice number, no.

Write these rules down for each field, and keep them strict. If you remove all dots, dashes and zeros before you compare, your tool gets a better score without getting any better. And never use "90% similar" for numbers: 1,200 and 7,200 are very similar.

## The scorer

This program compares one value per field. A wrong value counts twice, because a wrong answer was given **and** the right one was missed. Save it as `score_fields.py` and start it with `python score_fields.py`.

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

The amounts must already use a point and no thousands separator. `1,234` is one thousand in one country and one and a bit in another, so solve that before you compare.

## The number to show your boss

Scores per field tell a developer what to repair. For everybody else, one question matters: **how many documents can go through without a person?**

A document counts only if every field in it is right. In the example, the invoice number is right in all eight, and total and due date in six of eight. Together, only four of the eight invoices are complete.

This number also tells you what the tool is worth. If half of the documents still need a person, you save less than half of the work, because checking takes time as well.

## Let it say "I'm not sure"

The best way to improve that is often not a better model but a simple check. If the lines of an invoice don't add up to the total, send it to a person. Now you have two groups: accepted automatically, and sent to somebody.

Measure the first group separately. The mistakes in there are the ones nobody will see. How such checks work is in [the article on processing PDFs](/blog/pdf-document-processing-python-pipeline/).

## Keep the test

Save the documents, the correct values and the results. When you change the tool, the model or the settings, run the same test again. Keep a few documents aside that you never use while improving, or you'll end up with a tool that is excellent at exactly these twenty.

## Try it without code

The Excel scorecard below does all of this. You paste the correct values next to the extracted ones, and it shows which field fails and how many documents are ready to use.

Would you like to know what is possible with your own documents? [Describe one of them and the values you need](/contact/#project-request). Please don't send confidential files through the form.
