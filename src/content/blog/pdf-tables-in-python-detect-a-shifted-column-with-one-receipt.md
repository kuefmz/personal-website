---
title: "PDF tables in Python: detect a shifted column with one receipt"
description: "A PDF parser can return every word in the right reading order and still put a number in the wrong column. That is especially easy to miss when a table…"
publishedAt: "2026-12-14"
tags: ["PDF", "Data engineering"]
category: "Engineering"
---

## The bug that hides in a correct-looking extraction

A PDF parser can return every word in the right reading order and still put a number in the wrong column. That is especially easy to miss when a table contains a blank cell. If the discount cell is empty, an extraction routine may omit it rather than preserve its position. The line total then appears where the discount should be, or vice versa.

A search for a particular amount will not catch this. If the expected total, CHF 21, appears somewhere in the extracted text, a test that merely checks for “21.00” can pass even when the amount sits under the wrong heading. The output may look plausible when printed as a single line of text, while its structure is wrong.

This is a small example of a broader testing principle: check not only what values were extracted, but where they landed and whether their relationships still make sense. A deliberately awkward receipt gives you a compact way to test all three.

## Build one receipt that exposes the shift

Create a receipt table with the columns Item, Quantity, Unit price, Discount and Line total. Include exactly two rows:

Item A: quantity 2, unit price CHF 12, discount CHF 3, line total CHF 21.

Item B: quantity 1, unit price CHF 8, blank discount, line total CHF 8.

The arithmetic is straightforward. For Item A, two units at CHF 12 make CHF 24; subtracting CHF 3 gives CHF 21. For Item B, one unit at CHF 8 makes CHF 8. If this supplier’s blank discount cell means no discount, that row’s discount is zero for the purpose of this test. The expected total is CHF 29.

The blank is intentional. A receipt with a value in every cell may let a parser shift data without making the error obvious. Here, the blank tests whether the extraction preserves the empty discount position. Make the table visually realistic enough to exercise the same layout your production parser encounters: aligned headings, ordinary spacing, and a visible border or separation between columns if the supplier’s receipt uses one. Keep the test fixture minimal; avoid extra rows or notes that make it harder to identify which part of the layout triggered a failure.

Write down the expected table before running the parser. That prevents the test from simply repeating whatever the parser happens to return. Treat the expected result as the specification for this receipt, not as a guess derived from the extracted output.

## Preserve the blank as data

A blank cell and a missing cell are not the same thing. In a structured table, a blank discount means the row has a discount column whose value is empty. A missing discount column means the extracted row has fewer cells than expected. If you discard empty strings too early, both cases can collapse into the same representation.

For this receipt, decide explicitly how to represent the blank. One sensible expected row is a five-cell sequence: Item B, quantity 1, unit price 8, empty discount, line total 8. The empty value might be represented as an empty string, null, or a dedicated missing-value marker, depending on the parser and the rest of your pipeline. What matters is that the position remains identifiable until you apply the supplier-specific interpretation.

Only after confirming that the blank occupies the discount column should the test convert it to zero for arithmetic. This distinction makes failures easier to diagnose. If the row arrives with four cells, the structure is wrong. If it arrives with five cells but the blank is in another position, alignment is wrong. If it arrives in the expected shape but a numeric value is incorrect, investigate parsing or normalisation instead.

Document the assumption beside the test: for this supplier, an empty discount cell means no discount. Do not silently apply that rule to every receipt. Another supplier could use a blank to mean “not provided,” and treating that as zero would create a different error.

## Test structure before totals

Start with the table’s shape. Assert that the parser returns two data rows and five columns, excluding the header if your parser includes it in the result. Then check that the second row’s discount cell is blank and that its line-total cell contains 8. These checks catch the specific shift even if all the same words and numbers are present somewhere in the output.

Next, test each row’s arithmetic using the values in their expected positions. For Item A, quantity multiplied by unit price, less discount, must equal the line total: 2 × 12 − 3 = 21. For Item B, after applying the documented blank-means-zero rule, 1 × 8 − 0 = 8. Finally, add the line totals and compare the result with CHF 29.

Keep these checks separate rather than relying only on the grand total. A wrong row could be offset by another wrong row, leaving the sum unchanged. Likewise, a correct grand total does not prove that the blank cell stayed in the right place. The row count, cell positions, row arithmetic and overall total each answer a different question.

In Python, express the expectations as ordinary data and use clear assertions. For example, define the expected rows as lists in column order, with the blank discount represented consistently. Then assert that the extracted rows have the expected length, that the second row’s discount value is blank, and that the parsed numeric values match the expected values. A helper that converts a blank discount to zero should be narrow and explicit: apply it to the discount field, not indiscriminately to every empty cell.

## Normalise carefully, and respect money

PDF extraction often returns numbers as text. Before comparing them, normalise the strings in a controlled way. Trim surrounding whitespace, remove a currency label such as “CHF” where appropriate, and convert the remaining amount to a numeric representation. Be deliberate about decimal separators and thousands separators: a value written as “1’234.50” is not safely handled by blindly replacing punctuation.

For a small test fixture, you can use decimal arithmetic rather than binary floating-point arithmetic. Monetary values such as 12, 3 and 21 happen to be represented cleanly in many simple examples, but decimal values can reveal rounding differences. Python’s Decimal type is suitable for representing decimal amounts when you construct it from strings, such as “12.00”, rather than from a floating-point value. Decide how the receipt prints fractional amounts and compare using that same precision.

Keep the original extracted text available while normalising. If a test fails, it is useful to see whether the parser returned “8.00”, “CHF 8.00”, or a value with an unexpected space. A normalisation step should make the value comparable without hiding a structural defect. In particular, do not flatten a row into one string and then search it for amounts: that throws away the very column positions the test is meant to protect.

## Handle tax as a separate layer

The expected CHF 29 is the sum of the two line totals in this example. That does not necessarily mean every receipt’s final payable amount should also be CHF 29. A supplier may print tax separately, or include a separate tax row. If tax is shown separately, compare the item subtotal first and test the tax calculation and final amount as separate steps.

Keep the receipt’s layers distinct: line totals, subtotal, tax, and amount due. A parser can extract each number correctly yet assign a tax amount to the wrong label. Conversely, a subtotal comparison can fail because the test accidentally includes tax twice. Clear expectations make it possible to tell these cases apart.

For this deliberately small fixture, omit tax unless the supplier’s layout requires it to reproduce the relevant table. If you include it, state whether the CHF 29 figure is the subtotal before tax or the final amount. Do not change the meaning of the expected total halfway through the test. The purpose is not to model every accounting rule; it is to verify the table structure and arithmetic that this receipt actually presents.

## Keep the fixture useful after parser changes

Save the cropped table from the receipt alongside the expected cells. A crop should include the headings and enough surrounding context to preserve the column layout, while excluding unrelated receipt content that does not affect this test. Store it as a fixed test input and run the same extraction steps against it whenever you change the parser, its settings, or the code that converts extracted tables into records.

A useful failure message points to the broken assumption. Instead of reporting only that an assertion failed, identify the row and field: the expected blank discount in row two was not blank, or the expected line total 8 appeared in a different column. Include the extracted row in the diagnostic output when practical. That makes it easier to distinguish a changed parser result from a defect in the test itself.

Do not make this one receipt stand in for every possible document. It is a focused regression test for a specific, awkward case: a blank discount cell beside a line total. Add other fixtures when you need to test different layouts, currencies, decimal conventions or tax presentations. Keep each fixture tied to an explicit expectation so a failure has a clear meaning.

The essential test is small: two rows, one deliberate blank, two line calculations, and a total of CHF 29. But it checks more than whether the right words can be found. It verifies that the blank stays in its column, that each amount belongs to the intended field, and that the arithmetic remains coherent. That is the difference between extracting text and trusting a table.

## Further reading

[Pdf document processing python pipeline](https://jeniferciuciukiss.com/blog/pdf-document-processing-python-pipeline/) · [Evaluate pdf extraction accuracy python](https://jeniferciuciukiss.com/blog/evaluate-pdf-extraction-accuracy-python/)
