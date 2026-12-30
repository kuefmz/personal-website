---
title: "PDF Processing in Python: From a Pile of PDFs to Data You Can Trust"
description: "How to process PDFs in Python: read text or use OCR page by page, extract fields, check that the numbers add up, and send doubtful documents to a person."
seoTitle: "PDF Processing in Python, Step by Step"
publishedAt: 2026-09-04
updatedAt: 2026-12-30
tags: ["PDF Processing", "Python", "OCR", "RAG", "Document AI", "Data Engineering"]
category: "Document AI"
draft: false
downloads:
  - file: "pdf-document-processing-python-pipeline/example-invoices.pdf"
    label: "The example PDF with the three invoices"
---

Getting text out of a PDF takes three lines of Python. Getting data that you can put into your accounting without looking at it is a different job.

The difference is what happens when something is wrong: a page is a scan, two digits are swapped, a supplier changes the layout. This article shows how I would build that, with a small example you can run.

## The example: one file, three invoices

The notebook makes a PDF with three pages and reads it. This is what comes out:

| Page | What it is | What the program does |
| ---: | --- | --- |
| 1 | An invoice with text | Accepts it: 120.00 + 80.50 is 200.50 |
| 2 | The same kind of invoice, as a picture | Finds no text and sends the page to OCR |
| 3 | An invoice where the total is wrong | Reads 354.00 perfectly, and stops, because the lines add up to 345.00 |

Page 3 is the important one. The program made no mistake in reading. A better model would not have helped. Only the check found it.

## Step 1: Decide for each page, not for each file

A PDF can contain text, pictures of text, or both. If somebody scanned one page into a digital contract, a decision for the whole file is wrong for one part of it.

```python
def needs_ocr(page):
    return len(page.get_text().strip()) < 20 and bool(page.get_images())
```

Read the text where there is text. It is faster than OCR, and it doesn't confuse a 1 with a 7. Use OCR only where you have to. The limit of 20 characters is a starting point, so try it on your own files. Some scanners also add a hidden text layer that is full of errors, so look at a few of those by hand.

This example uses [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/recipes-text.html). Check its licence before you use it in a commercial product. [pypdf](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) is an alternative for reading text.

## Step 2: Start with simple rules

If you know what you are looking for, you often don't need a language model:

```python
total = re.search(r"Total\s+CHF ([\d.]+)", text)
```

A rule like this costs nothing, gives the same result every time, and you can see why it failed. It works well when the documents look alike.

When every supplier has another layout, or the information is hidden in a sentence, a model is the better tool. You can use both: rules for the ten suppliers that send most of the invoices, a model for the rest. What comes next stays the same.

## Step 3: Check every value as if a stranger had typed it

This is the step that turns extracted text into data you can trust. Good checks use something that the document says twice:

- Do the lines add up to the total?
- Is the VAT the right percentage of the amount?
- Is the due date after the invoice date?
- Does the check digit of the IBAN fit?
- Do we know this supplier, and is this invoice number new?

None of this needs AI. And it works for values from a rule, from OCR and from a model alike.

## Step 4: Remember where each value came from

Store the page number and the piece of text next to every value. When somebody asks "where does this 354.00 come from?", they should get an answer in seconds, not search through a 40-page file.

It also makes step 5 much faster.

## Step 5: Give the doubtful ones to a person, and make it easy

No tool reads everything correctly. The question is whether it tells you when it didn't.

Show the person the value, the reason ("lines add up to 345.00") and the place on the page. They correct one number and continue. They should not have to read the whole document again, because then you saved nothing.

Keep these corrections. They are the best test data you will ever get.

## Step 6: Watch what changes

Count each week how many pages went to OCR, how many documents failed a check, and how many went to a person. If one of these numbers jumps, a supplier probably changed their invoice. You want to hear that from your numbers, not from your accountant.

How to measure whether the values are right is in [a separate article, with an Excel scorecard](/blog/evaluate-pdf-extraction-accuracy-python/).

## And where does a chatbot fit in?

If people want to ask questions like "which contracts end next year?", searching the documents with a language model helps, and I explain it in [the article on LlamaIndex](/blog/llamaindex-for-pdf-processing/). For values that go into another system, I'd stay with the steps above. You can test a number. A paragraph is harder to test.

## Start with one document type

Take the document that costs your team the most time. Collect twenty of them, write down the five values you need, and add one check. That is a small project, and it shows you quickly if more is worth it.

I have built PDF processing for business documents in production, and you can read about it on [the project page](/projects/pdf-processing-platform/). If somebody in your company copies numbers from PDFs by hand, [tell me which document it is](/contact/#project-request).
