---
title: "Why matching row counts can hide a PostgreSQL migration error"
description: "A migration copies three invoices worth 20, 30 and 50 francs. The destination contains three invoices worth 20, 20 and 60 francs. Both databases report…"
publishedAt: "2026-12-14"
tags: ["PostgreSQL", "Data engineering"]
category: "Engineering"
---

## The arithmetic can agree while the records do not

A migration copies three invoices worth 20, 30 and 50 francs. The destination contains three invoices worth 20, 20 and 60 francs. Both databases report three rows. Both add up to CHF 100. A row-count check and a grand-total check pass, yet one invoice is understated and another is overstated.

This is not a failure of arithmetic. It is a mismatch between what the checks measure and what the migration needs to preserve. A count answers, “How many rows are here?” A total answers, “What is the sum?” Neither answers, “Does each invoice have the right amount?”

The same problem appears with customer balances, inventory quantities, payment records and other data where individual identities matter. A global total is useful as a broad warning signal: a large discrepancy can reveal missing or duplicated data. But it is a weak certificate of correctness. Errors can offset one another, as in the invoice example, or be too small to noticeably affect a large total.

A reliable reconciliation therefore needs several views: overall counts and totals, plus comparisons at the level where mistakes matter. For invoices, that usually means checking each invoice ID, currency and amount. The goal is not to collect the largest possible set of metrics. It is to choose checks that would expose plausible errors in the migration’s transformations.

## Define what “the same data” means

Before comparing databases, state what one compared record represents. Is it an invoice header, an invoice line, a posted invoice balance, or an invoice as it appeared at a particular point in time? Those are different units. Comparing invoice headers on one side with invoice lines on the other will produce misleading counts and totals even if the migration is sound.

Write down the expected mapping. For a straightforward migration, it might be: each source invoice ID appears once in the destination, with the same currency and amount. If the destination intentionally changes the structure, describe the rule instead: each destination line carries an original invoice ID, and the lines for that ID must sum to the source invoice amount.

Then define the population. “All invoices” can be ambiguous if some are draft, void, archived or created during the migration. Specify the included statuses, the cutoff time, and any intentional exclusions. Record these choices with the migration run so a later comparison can be repeated rather than reconstructed from memory.

This step also makes expected differences explicit. If identifiers are remapped, keep a mapping table from source IDs to destination IDs. If an amount is transformed, document the transformation. A reconciliation should distinguish a known, approved change from an accidental mismatch; it should not quietly treat every difference as acceptable.

## Compare a consistent snapshot

A comparison is only meaningful if both sides represent the same logical moment. Suppose the source export includes an invoice updated just before the cutoff, while the destination was checked before that invoice arrived. The resulting mismatch may look like a migration defect even though the two extracts cover different periods.

Choose and record a cutoff, such as a specific timestamp, and apply the same inclusion rule on both sides. When writes continue during migration, use a process that gives the comparison a consistent view: for example, pause relevant writes for the final reconciliation, or use a documented change-capture and catch-up step before taking the destination extract. The right method depends on the migration design; the essential requirement is that the compared populations align.

In PostgreSQL, a read-only transaction at repeatable-read isolation can keep queries within one database on a stable snapshot. It does not, by itself, make snapshots across two separate database systems identical. Coordinate the cutoff and migration process across both sides, and retain the extract times and parameters.

A practical extract should include stable identity and the fields that define correctness. For invoices, that means invoice ID, currency and amount. Add status or an effective timestamp if those determine inclusion. Avoid comparing only presentation fields, such as formatted currency strings, when the underlying stored values are available.

## Normalize carefully, then compare by key

Compare money in minor units wherever the data model permits it: for example, 2,000 rappen rather than a floating-point value displayed as 20.00 francs. Decimal and integer representations make the comparison rule clearer than binary floating-point arithmetic. Keep the currency alongside the amount; 100 units of one currency are not interchangeable with 100 units of another.

If the source stores decimal amounts, convert them using the agreed currency precision and rounding rule. Do not assume every currency has the same number of minor units. Do not round both sides merely to make their displayed values look alike. A normalization rule should be part of the migration specification, not an improvised cleanup step in the reconciliation query.

Next, check uniqueness before checking values. A duplicate invoice ID can cause confusing results: a join may multiply rows, while a grouping operation may hide the duplication by combining them. Run a duplicate check on each extract, then compare the key sets.

The comparison sequence is straightforward: identify duplicate IDs; find source IDs absent from the destination; find unexpected destination IDs; then compare currency and amount for IDs present on both sides. In PostgreSQL, a full outer join between the two extracts on the stable ID is a useful way to expose missing keys and changed values in one result. Label each case distinctly—missing, extra, currency mismatch or amount mismatch—so the output points to a type of problem rather than just a failed total.

Sort the extracts by stable ID before saving or reviewing them. Sorting does not make data more correct, but it makes repeat comparisons easier to inspect and reduces noise when a small set of rows changes between runs.

## Adapt the check when the shape changes

A migration may split one source invoice into several destination lines. In that case, comparing row counts is not meaningful: one source header may legitimately become multiple lines. First group destination lines by the original invoice ID, then compare the resulting invoice-level amount and currency with the source.

For example, a source invoice for CHF 50 might become two lines of CHF 30 and CHF 20. The line count differs, but the invoice-level total matches. Conversely, lines of CHF 20 and CHF 30 attached to the wrong original invoice can leave the grand total unchanged while producing incorrect invoices. Grouping by the preserved source ID catches that error.

Be careful with aggregation. If a destination line can have a different currency from its invoice, grouping by invoice ID alone is not enough; group by both original invoice ID and currency, and treat unexpected currency combinations as exceptions. Likewise, if lines include taxes, discounts or credits, define which components belong in the compared amount. The query should express the business meaning of the figure, not merely sum every numeric column available.

For intentional one-to-many or many-to-one mappings, preserve enough lineage to verify the mapping. A stable source ID on each destination record, or a separate mapping table, turns a vague “the totals differ” investigation into a traceable check of which source records contributed to each destination result.

## Make rounding a repeatable test

Rounding rules are a common source of small, systematic differences. Consider a receipt with two taxable items priced at CHF 0.05 each and a tax rate of 7.7 percent. If tax is calculated and rounded per line to the nearest rappen, each line’s tax is CHF 0.00385, which rounds to CHF 0.00; the receipt tax is CHF 0.00. If the amounts are summed first, CHF 0.10 multiplied by 7.7 percent is CHF 0.0077, which rounds to CHF 0.01. The same inputs produce different results because the rounding point differs.

Document the rule that the migration is meant to preserve: whether rounding occurs per line or per receipt, how ties are handled, and which precision applies. Use one worked receipt like this as a repeatable test case. Run it through the source calculation, the migration transformation and the destination calculation. Record the expected intermediate and final values, not just the final total.

This small test is more useful than relying on a broad total because it isolates the rule. If it fails, investigators can see whether the discrepancy comes from input precision, aggregation order, currency conversion or rounding. Keep the test alongside the migration checks and run it during rehearsals as well as after the final load.

## Turn reconciliation into a release check

A useful reconciliation report separates summary signals from record-level findings. Include source and destination row counts, totals by currency, duplicate-key counts, missing and extra IDs, and mismatches in currency or amount. For split records, report both line counts and grouped invoice-level results. Summaries help locate the scale of a discrepancy; the detailed exceptions explain it.

Make failure conditions explicit before running the migration. For example, duplicate invoice IDs may be an unconditional stop, while a small set of documented exclusions may be reviewed separately. Avoid treating “the total is close” as a pass unless a defined tolerance is justified by the data model and rounding rules. For exact minor-unit amounts, an unexplained one-rappen difference is still a difference to investigate.

Save the query version, cutoff, parameters and results for each rehearsal and final comparison. If a check fails, classify the exceptions, correct the cause, and rerun the same checks against a fresh, consistent extract. Do not edit the report manually to make the numbers agree; preserve the original findings and the explanation for any approved exception.

Counts and grand totals remain valuable, but they are opening checks, not proof. The stronger question is whether each source identity has the expected destination identity and values under a clearly documented transformation. When the comparison is keyed, currency-aware, snapshot-consistent and explicit about rounding, compensating errors have fewer places to hide.

## Further reading

[Sqlite to postgresql production migration](https://jeniferciuciukiss.com/blog/sqlite-to-postgresql-production-migration/) · [Sqlite postgresql migration project checklist](https://jeniferciuciukiss.com/blog/sqlite-postgresql-migration-project-checklist/)
