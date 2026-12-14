---
title: "Python OCR accuracy: what one wrong digit costs an invoice"
description: "A system can read 999 of 1,000 characters correctly and still turn CHF 180 into CHF 980. The character score looks excellent; the extracted invoice total is…"
publishedAt: "2026-12-14"
tags: ["OCR", "Data engineering"]
category: "Engineering"
---

## Why 99.9% can still be a bad result

A system can read 999 of 1,000 characters correctly and still turn CHF 180 into CHF 980. The character score looks excellent; the extracted invoice total is wrong by CHF 800. That is the difference between measuring text and measuring whether the information a workflow depends on is correct.

OCR accuracy is often reported as a character or word score. Those measures are useful for comparing recognition performance, but they can hide the consequences of a small, consequential error. A misplaced decimal point, a misread currency symbol or one changed digit may matter more than several misspelled words in a supplier’s address. The practical question is not simply “How much text did the system recognise?” It is “Which fields are right, which errors can pass unnoticed, and what does each failure cause next?”

For invoice processing, a field-level view is a better starting point. Treat the supplier name, invoice number, currency, invoice date, tax amount and total as separate results. A correct address should not compensate for an incorrect total in a single averaged score. And a blank field should count as a failure if the workflow needs a value there. Otherwise, a system that avoids making a prediction can look more accurate than it is.

## Build a small, representative scorecard

Start with ten invoices from different layouts. Include examples with different suppliers, page designs, scan quality and ways of displaying totals. Ten is a practical first sample, not a statistically conclusive benchmark. Its purpose is to reveal obvious failure patterns and establish a repeatable measurement method.

Before running OCR, record the reference values by hand. This is your ground truth: the values you will use to judge the extracted results. For each invoice, capture the fields that matter to the next step, such as supplier, invoice number, currency and total. Keep the original document alongside the reference so that a disputed value can be checked.

Compare every extracted field against its reference. Define what counts as a match in advance. For example, decide whether supplier names may differ in punctuation or whether the invoice number must match exactly. For monetary amounts, compare both the numeric value and the currency. CHF 180.00 is not equivalent to EUR 180.00, and 180.00 is not equivalent to 980.00.

Keep missing values in the denominator. If nine totals are correct and the tenth is blank, total accuracy is 90%, not 100% among the nine values returned. Report both the number of correct fields and the number expected: “9 of 10 totals correct” is clearer than a percentage alone. As the sample grows, retain the same rules so comparisons remain meaningful.

## Separate escaped errors from review work

Not all failures have the same operational effect. A wrong value that passes automatic checks may reach payment, posting or another downstream step. A blank or low-confidence value sent to a person creates review work instead. Track these groups separately.

For each field, record at least four outcomes: correct and accepted automatically; incorrect but accepted automatically; sent for review; and missing or otherwise unusable. This makes it possible to see two different kinds of performance. The first is the rate of errors that escape safeguards. The second is the amount of work the system sends to people.

A model update can improve one measure while worsening another. It might return more values automatically, reducing the review queue, while also allowing more incorrect totals through. Or it might become more cautious, sending uncertain cases to review and reducing escaped errors at the cost of more manual checks. Neither outcome is inherently better in every workflow. The right balance depends on the consequences of a wrong field and the capacity for review.

A useful scorecard therefore shows results by field and outcome, not just one overall number. If invoice numbers are frequently routed for review but totals are usually accepted correctly, that is a different problem from a system that confidently misreads totals. The distinction points to different fixes.

## Use validation as a safety net, not a substitute for reading

Validation rules can catch inconsistencies, but they do not prove that a value is correct. A total may be a plausible amount and still belong to the wrong line, page or currency. Use checks to flag suspicious results rather than to certify them blindly.

For example, compare a detected total with the sum of extracted line items when those values are available. Check whether tax, subtotal and total appear internally consistent. Confirm that a currency code or symbol was found, and flag cases where the currency is absent or ambiguous. A total that differs sharply from other values on the same document may deserve review, but a plausible total can still be wrong.

Design checks around the structure of the documents you process. A simple rule such as “the amount must be below a fixed threshold” may reject legitimate invoices or miss an error that remains within the threshold. Prefer checks that rely on relationships among fields, and document why each rule exists. When a rule flags a document, keep the reason visible to the reviewer: “currency missing” is more useful than a generic “validation failed.”

Python can help organise these checks after OCR has returned structured values. A script can compare extracted fields with the reference set, calculate per-field match rates and count blanks as failures. It can also report how many incorrect values were accepted automatically versus routed for review. The important design choice is not the programming language; it is preserving the reference values, decision rules and outcome categories so the evaluation can be repeated.

## Turn examples into a repeatable test

A ten-invoice sample is a starting point. Add documents when you encounter a new layout or a new failure, and retain earlier examples as a regression set. After changing the OCR model, preprocessing, field extraction rules or validation logic, run the same documents again. This reveals whether the change fixed one issue while introducing another.

Keep examples of difficult cases, not only clean scans. Include faint print, skewed pages, small type, tables, multiple amounts and totals that appear in more than one place. Label the relevant field locations or reference values clearly. If a document contains both a subtotal and a final total, note which one the workflow expects. Otherwise, an apparent OCR error may actually be an extraction rule choosing the wrong field.

Review errors by cause. Was the digit itself misread? Did OCR read the page correctly but the extraction step select the wrong number? Was the currency dropped? Did a page boundary or table layout confuse the pipeline? These failures require different interventions. Improving image preprocessing will not necessarily fix a rule that selects the first amount on the page instead of the invoice total.

When evaluating a change, compare the same fields on the same documents and show counts alongside percentages. With small samples, one invoice can move a rate substantially. A result such as “9 of 10 totals correct, up from 8 of 10” communicates the evidence more honestly than a percentage presented without its denominator.

## Put a price on the right kind of error

The cost of a wrong digit depends on what happens next. A misread invoice number may create a duplicate or make a document difficult to find. A wrong total may lead to an incorrect posting or payment. A blank field may delay processing and require manual entry. These are different costs, and they should not be collapsed into a generic accuracy score.

Estimate costs using your own workflow rather than assuming a universal figure. For each error type, record the time needed to detect and correct it, whether it triggers rework, and what downstream action it can affect. For review cases, measure the time spent opening the document, locating the field and confirming the value. For escaped errors, record how they are discovered and what correction is required. Avoid treating every error as equally expensive.

This makes model decisions more concrete. If automatic acceptance saves review time but increases the number of wrong totals that escape, compare the measured review savings with the effort and risk associated with those errors. If a stricter confidence threshold sends more cases to people, measure the added workload rather than guessing. Confidence scores can help route documents, but calibrate them against observed correctness: a score is useful only if it corresponds meaningfully to the chance that a field is right.

## Measure what matters, then improve it

A reliable invoice OCR evaluation is not a single score. It is a field-level account of correctness, missing values, escaped errors and review workload, tested against a documented set of real documents. Begin small, define exact matching rules, preserve a reference set and rerun it after changes.

Most importantly, make the score reflect the workflow’s priorities. If a total can change what happens to an invoice, measure totals directly. If blank invoice numbers create substantial follow-up work, count blanks and track their review burden. A character score can tell you whether text recognition is improving. It cannot, by itself, tell you whether CHF 180 became CHF 980—or whether anyone caught it before the mistake mattered.

## Further reading

[Evaluate pdf extraction accuracy python](https://jeniferciuciukiss.com/blog/evaluate-pdf-extraction-accuracy-python/) · [Python pdf ocr layout business documents](https://jeniferciuciukiss.com/blog/python-pdf-ocr-layout-business-documents/)
