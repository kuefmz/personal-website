---
title: "SQLite to PostgreSQL: catch duplicate customers before import"
description: "A customer table can have a unique primary key and still contain duplicates that matter. The IDs identify rows; they do not prove that each row represents a…"
publishedAt: "2026-12-14"
tags: ["PostgreSQL", "Data engineering"]
category: "Engineering"
---

## Why different IDs can represent the same customer

A customer table can have a unique primary key and still contain duplicates that matter. The IDs identify rows; they do not prove that each row represents a distinct person or account. Two source rows with different IDs may become one account under a rule introduced for the PostgreSQL system.

Suppose the shop’s new policy is one account per email after trimming surrounding spaces and converting the address to lowercase. The source contains:

id | email
---|---
104 | Alex@example.org
287 |  alex@example.org

Those rows are distinct to the database if their IDs differ and the email values are stored as written. But under the proposed rule, both produce the same key: alex@example.org. Importing them unchanged may create duplicate accounts, fail a new uniqueness constraint, or leave the application unsure which account to use.

That is why duplicate checking belongs before import, not just after it. The useful question is not only “Are there repeated values in this column?” It is “Which source records become equivalent under the target’s intended business rule?” Make that rule explicit first. Trimming, case conversion, punctuation removal, and email validation are separate choices; do not silently combine them into a vague idea of “cleaning”.

## Build a collision report on a staging copy

Start with a copy of the SQLite data, or a read-only staging environment, so that investigation cannot alter production records. The following query groups non-null emails by the proposed key:

SELECT lower(trim(email)) AS k, count(*) AS row_count
FROM customers
WHERE email IS NOT NULL
GROUP BY lower(trim(email))
HAVING count(*) > 1;

This report gives the keys that occur more than once, but it is only a summary. For every returned key, retrieve the original IDs and values:

SELECT id, email, lower(trim(email)) AS proposed_key
FROM customers
WHERE email IS NOT NULL
  AND lower(trim(email)) IN (
    SELECT lower(trim(email))
    FROM customers
    WHERE email IS NOT NULL
    GROUP BY lower(trim(email))
    HAVING count(*) > 1
  )
ORDER BY proposed_key, id;

Review the original records, not just the normalized output. Confirm whether each group is a genuine account collision, an intentional shared address, an old address reused by another customer, or a data-entry mistake. A shared family inbox, for example, may be valid for more than one person even if the business rule expects one account per email. The query identifies a conflict with the rule; it does not decide what the records mean.

Also check the assumptions built into the expression. In SQLite, trim() without a character argument removes ordinary space characters at the ends; it is not a general instruction to remove every possible whitespace character. If tabs or other whitespace occur in the data, inspect them and decide deliberately whether they belong in the normalization rule. Avoid broad cleanup that changes values without a documented reason.

## Test the rule where it will run

SQLite and PostgreSQL do not necessarily compare or transform every text value in the same way. Character handling can depend on database settings, collations, extensions, and the exact expressions used. This matters especially for non-ASCII text: a report made with one database’s lower() is not a guarantee that the target will group the same values.

Run the collision check against a PostgreSQL staging database using the expression or stored key that the application will actually use. A basic check might be:

SELECT lower(btrim(email)) AS k, count(*) AS row_count
FROM customers
WHERE email IS NOT NULL
GROUP BY lower(btrim(email))
HAVING count(*) > 1;

Then compare the resulting groups with the SQLite report. Do not assume the two reports are interchangeable merely because the SQL looks similar. Include representative values from the real data, particularly names or email addresses containing accented letters and other non-ASCII characters. Verify the expected outcomes in the target environment rather than relying on a general statement about case conversion.

If the policy is “trim surrounding spaces and lowercase”, implement that exact policy consistently. If the business wants a different rule, define it before migrating. For example, removing punctuation or treating visually similar characters as identical would be a larger transformation with different consequences. Do not add such behaviour just because it reduces the number of reported collisions.

## Decide what consolidation means

A collision report is a decision queue, not an instruction to delete rows. For each group, decide which customer record will represent the account after import. The choice may depend on an established account status, a verified contact address, the completeness of the profile, or a review by the team that owns customer records. Record the reason and the decision so the same case is not reconsidered differently later.

Most importantly, decide what happens to related data before consolidating accounts. Orders, returns, support notes, subscriptions, and other records may refer to the source customer ID. If two customer rows become one target account, every related record needs a defined destination. Choosing a surviving customer row does not automatically move its history.

Create an explicit mapping table, even if it is temporary:

source_customer_id | target_customer_id | decision
---|---|---
104 | 104 | retained
287 | 104 | merged into retained account

The mapping should cover every source customer ID, not only the duplicate groups. For a customer retained as-is, map the source ID to its corresponding target ID. For a consolidated record, map it to the chosen target ID. Check that no source ID is missing and that every target ID in the mapping exists or will be created.

Use this mapping when loading dependent records. Rather than copying an order’s old customer ID directly, resolve that ID through the mapping. This makes the relationship change visible and repeatable, instead of burying it in one-off import logic.

## Reconcile the history, not just the row counts

Counts are useful but insufficient. If a source customer has 12 orders and the target account receives 11, the customer row may look correct while the migration is incomplete. For each mapping group, compare the source and target order totals and, where appropriate, additional measures such as order counts by status or the sum of order amounts. Use the same inclusion rules on both sides; cancelled or archived orders should not be included on one side and omitted on the other without explanation.

A practical reconciliation starts from the mapping. Aggregate source orders by their mapped target ID, then compare those results with target orders grouped by target customer. Investigate any difference rather than treating an overall total as proof. Two errors can cancel each other out: one account may be short while another has too many orders, leaving the grand total unchanged.

Also check for orphaned relationships: source orders whose customer IDs do not appear in the mapping, and target orders whose customer IDs do not exist. These checks catch a different class of problem from duplicate emails. Both matter because a successful import with half a customer’s purchase history missing is still a failed migration.

Keep the report, mapping, decisions, and reconciliation results together as migration artefacts. If the import must be repeated, those records help ensure that the same source rows resolve to the same target accounts and that the same history is accounted for.

## Enforce the rule after the data is clean

Once collisions have been reviewed and resolved, protect the target from recreating them. If the intended rule is based on a normalized email, consider storing a normalized key or enforcing uniqueness on the corresponding expression in PostgreSQL. The implementation should match the rule used in the pre-import report. A constraint based on one expression and an application check based on another creates two definitions of “duplicate”.

Before adding a uniqueness constraint, run the target-side collision report again. The constraint should be the final guard, not the mechanism for discovering a long list of unresolved records during a production import. Test inserts and updates in staging too: a rule that blocks duplicate imports should also behave as expected when a user changes an email address.

Finally, preserve the original email value if it has operational or audit value. The normalized key can support matching without replacing the customer’s recorded input. Keep the transformation understandable: document what is trimmed, what is lowercased, how nulls are handled, and how exceptions are reviewed.

The safest migration is not the one that makes every warning disappear. It is the one that distinguishes true duplicates from legitimate shared data, assigns every source identity deliberately, and proves that related records followed the right account. That turns a duplicate check from a last-minute import fix into a controlled part of the migration plan.

## Further reading

[Sqlite to postgresql production migration](https://jeniferciuciukiss.com/blog/sqlite-to-postgresql-production-migration/) · [Sqlite postgresql migration project checklist](https://jeniferciuciukiss.com/blog/sqlite-postgresql-migration-project-checklist/)
