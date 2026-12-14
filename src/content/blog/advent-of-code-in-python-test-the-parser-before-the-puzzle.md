---
title: "Advent of Code in Python: test the parser before the puzzle"
description: "Your example passes. The full input fails. It is tempting to conclude that the algorithm has a subtle flaw, then start changing loops and conditions until…"
publishedAt: "2026-12-14"
tags: ["Python", "Advent of Code"]
category: "Engineering"
---

## The puzzle may not be the problem

Your example passes. The full input fails. It is tempting to conclude that the algorithm has a subtle flaw, then start changing loops and conditions until the answer looks plausible. Before doing that, inspect what the parser actually received.

In Python, print repr() of the first and last records. For example, if records is your list of input lines, try print(repr(records[0])) and print(repr(records[-1])). The representation makes otherwise invisible characters visible: a record ending in a newline may appear as 'A\n', while a clean record appears as 'A'. If the last record looks different from what you expected, you have a concrete lead. If it looks right, you have ruled out one common source of confusion.

This is a small habit with a useful payoff. It puts evidence between “the sample works” and “the algorithm must be wrong.” Advent of Code inputs are often small enough to inspect, but large enough that a stray blank line can hide among hundreds of records. Treat parsing as part of the puzzle, not as plumbing you can safely skip.

## Ask what each line means

Before writing a parser, describe the input in terms of the puzzle. Is each non-empty line a value? Does an empty line separate groups? Can spaces appear around a value? Does the final newline mean anything? These are not cosmetic questions. They define how text becomes data, and a different interpretation can produce a different puzzle.

Consider two records, A and B. Feed your parser three strings:

"A\nB"

"A\nB\n"

"A\n\nB"

Should all three produce the same result? The first two usually describe the same two records: one has no final line break, and the other has a line break after B. The third contains an empty line between A and B. If empty lines separate groups, it describes two groups, not one.

Write the expected result by hand before running the test. For example, if each group is a list of records, your expectations might be [["A", "B"]] for the first two strings and [["A"], ["B"]] for the third. That tiny table is a specification. It prevents the parser’s current behaviour from quietly becoming the definition of correct behaviour.

## Choose a line-splitting rule deliberately

Python’s splitlines() is a useful starting point for line-oriented input. It handles common line endings and does not leave an extra empty item just because the input ends with a final line break:

"A\nB".splitlines() gives ["A", "B"]

"A\nB\n".splitlines() also gives ["A", "B"]

"A\n\nB".splitlines() gives ["A", "", "B"]

That distinction fits many puzzle formats: a final newline is just the end of the final record, while an empty line in the middle remains available as a separator. By contrast, splitting explicitly on "\n" can leave a trailing empty string for a final newline. That may be fine if you account for it, but it is easy to mistake that artifact for a meaningful blank record.

Neither method answers every question. If whitespace-only lines should count as separators, decide whether to treat "   " like "". If spaces are meaningful data, stripping them would change the input. Make the choice explicit rather than applying strip() everywhere by habit. A useful parser is not merely short; it reflects the rules you intend to support.

## Keep group boundaries intact

A common shortcut is to split into lines and filter out every empty string. That works only when empty lines have no meaning. If they mark group boundaries, filtering them erases structure. The resulting list may still contain every number, so an initial glance can look reassuring, while the grouping logic has already been lost.

For a group-based puzzle, make a tiny fixture with two groups and assert their sizes as well as the final score. Suppose the input is:

1
2

10

The expected groups are [1, 2] and [10], with sizes 2 and 1. If the puzzle asks for the largest group sum, the expected score is 10. Test both the structure and the score. A score-only test could miss a parser that accidentally merges groups, especially when the chosen values happen to produce the same result under more than one interpretation.

Also decide what repeated separators mean. Does "1\n\n\n2" represent two groups with a harmless extra blank line, or an empty group between them? Does a leading blank line matter? Many puzzle inputs do not contain these cases, but a parser should either handle them intentionally or reject them clearly. Small tests make those decisions visible.

## Test the parser before the whole solution

Separate parsing from solving. A function that turns text into groups should be testable without calling the puzzle algorithm. For example, define parse_groups(text) to return a list of lists, and test it with literal input strings whose expected outputs you can read at a glance. Then test the scoring function with already-parsed groups. If one test fails, you know which layer to inspect.

A compact set of parser cases can cover more than the official example: ordinary input without a final newline, the same input with one, an internal blank separator, and perhaps a whitespace-only separator if your format allows it. Include a one-group input and a final group that ends at the end of the file. These cases are cheap to run and protect against assumptions that the sample may not exercise.

For numeric records, test conversion too. Decide whether a blank line is handled before calling int(), and whether surrounding spaces are allowed. If malformed input should produce a useful error, check that it does. A traceback from converting an empty string to an integer is technically informative, but a deliberate message such as “unexpected blank record inside a group” is much easier to diagnose.

## Don’t trust a matching total alone

Two parsing mistakes can cancel out in a total. If a puzzle’s score adds every value, losing group boundaries may leave the overall sum unchanged. If you accidentally drop one value but duplicate another, a total can match by coincidence. A successful final number is not proof that the parser understood the input.

This is why structural checks matter. Compare the number of groups, the size of each group, and a few boundary values against expectations. For larger inputs, print a compact summary: how many records were parsed, how many groups were produced, and the first and last group sizes. Avoid dumping the entire input unless you need it; a focused summary is easier to scan and less likely to bury the clue.

When a result differs from the expected answer, inspect one transformation at a time. Start with the raw text, then the list of lines, then the parsed groups, then the computed values. At each stage, compare a small, concrete example with what you expected. This is usually faster than rewriting a working algorithm based on a guess.

## A practical debugging sequence

When the example passes but the full input fails, pause before changing the solution. Print repr() of the first and last records. Check whether the input has a final newline, whether blank lines are being preserved, and whether whitespace is being stripped. Then run the three A-and-B cases through the parser and compare their outputs with the hand-written expectations.

Next, test a two-group fixture and assert the groups themselves, not just the answer. If those checks pass, move on to the puzzle logic with confidence that it is receiving the shape of data it expects. If they fail, fix the interpretation at the boundary rather than adding special cases deep inside the algorithm.

The broader lesson is simple: parsing is a small program with its own assumptions, edge cases, and contract. Give it a few focused tests. A final newline should not become a mystery, an empty line should not disappear by accident, and a plausible score should not stand in for correct structure. Often, one repr() and three tiny inputs can save a long detour through perfectly good logic.

## Further reading

[Advent of code 2026 day 1](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-1/) · [Advent of code 2026 day 3](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-3/)
