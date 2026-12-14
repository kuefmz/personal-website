---
title: "Advent of Code Part 2: when can you reuse Part 1?"
description: "A working Part 1 solution is often the most convenient place to begin Part 2. It already parses the input, handles the awkward cases, and produces an answer…"
publishedAt: "2026-12-14"
tags: ["Python", "Advent of Code"]
category: "Engineering"
---

## The tempting shortcut

A working Part 1 solution is often the most convenient place to begin Part 2. It already parses the input, handles the awkward cases, and produces an answer for a closely related task. Reusing it can save time and reduce duplicate code. But before carrying its result forward, ask a more important question: what information does that result still contain?

Imagine Part 1 asks how many distinct locations a journey visits. A natural solution records locations in a set, then counts the set’s members. The set is exactly right for that task: visiting a place once or five times makes no difference to the answer.

Now suppose Part 2 asks which location is visited twice first. The same set is no longer enough. It records membership, not order. Once the journey has been reduced to a set, the sequence of visits has been discarded.

That loss can be easy to miss because the Part 1 answer still looks useful. It may be a neat, compact object, and Part 2 may use the same words: “locations visited.” But a shared noun does not guarantee a shared information requirement. Before reusing a result, compare what each part needs to know, not just what each part appears to describe.

## A small example that exposes the problem

Consider two journeys:

A → B → A → B

A → B → B → A

Both visit the same distinct locations: A and B. Both visit each location twice. Their final sets are identical, and so are their frequency counts.

Yet their first repeated locations differ. In the first journey, A is encountered again before B. In the second, B is encountered again before A.

A function that accepts only the final set cannot answer both questions correctly. There is no clever condition or additional loop that can recover the missing order: the set does not contain it. The information was lost before the function was called.

Frequency counts do not fix this particular loss. They preserve how often each location appears, but not when those appearances occurred. A list of location counts might tell us that A appeared twice and B appeared twice; it still cannot distinguish the two journeys.

This is a useful test for any proposed Part 1 reuse: can two different inputs produce the same Part 1 summary but require different Part 2 answers? If yes, that summary is insufficient for Part 2. The example need not be large or complicated. Two locations and four visits are enough to reveal the boundary.

## Reuse the producer, not the information loss

The solution is not necessarily to write two separate parsers or duplicate the movement logic. Instead, reuse the part of the program that produces the ordered locations.

For example, a traversal function can yield each location as it is reached:

- Start at the initial location.
- Read the next instruction.
- Update the current location.
- Yield the new location in sequence.

Part 1 can consume this stream and add each yielded location to a set. At the end, it returns the set’s size. Part 2 can consume the same stream while maintaining its own set: if the next location is already present, it stops and returns that location; otherwise, it adds the location and continues.

The key design choice is that the shared function preserves the sequence. Each part then builds the summary appropriate to its own question. Part 1 reduces the stream to distinct membership. Part 2 uses the stream’s order to identify the earliest repeat.

This structure gives you reuse without forcing both parts to share the same final representation. It also makes the boundary between responsibilities clearer: one piece explains what happens at each step, while the callers decide what to remember about those steps.

The same idea applies if yielding values is inconvenient in your language. A function can return an ordered list, invoke a callback for each event, or expose a small iterator. The important property is not the programming technique. It is that the shared interface retains the details Part 2 needs.

## Match the data structure to the question

Data structures are not neutral containers. Each one preserves some properties and forgets others.

A set answers whether an item has appeared, but typically does not represent the sequence in which appearances happened. A frequency map answers how many times each item appeared, but not where those appearances fell in the sequence. An ordered list preserves sequence and repetition, but may require more storage than a set. A running total preserves a final aggregate, but usually cannot identify the individual steps that produced it.

Those are not flaws. They are trade-offs. A set is a good choice when the question is “How many distinct values are there?” It becomes a poor sole record when the question changes to “What was the first value to repeat?” The right structure depends on the information the next operation needs.

For the repeat-location task, Part 2 does not necessarily need to store the entire journey. It can process locations one at a time and keep a set of locations already seen. That set is sufficient because the ordered stream supplies the timing, while the set answers the membership question at each step. This is a useful distinction: a set alone is insufficient, but a set combined with the sequence as it arrives is enough.

In other puzzles, the needed combination may differ. A question about the largest distance reached might need a running maximum updated after every move. A question about the first time a total crosses a threshold needs the sequence of intermediate totals, not merely the final total. A question about the first occurrence of a particular pattern may need a rolling window of recent values. Preserve what the question asks you to observe, and summarize the rest.

## Make the changed requirement explicit in tests

When Part 2 changes what counts as a correct answer, update the tests to express that change. Do not rely only on the Part 1 examples: they may never distinguish between two implementations that preserve different amounts of information.

Keep both journeys from the opening example in your tests. They have the same final set and the same frequency counts, but different first repeats. Together, they establish that the implementation respects order rather than merely counting values.

Add small boundary cases as well. What should happen if no location is revisited? What if the starting location is considered visited before any movement? What if the very first move returns to the start? The answer depends on the puzzle’s wording, so make that interpretation visible in the code and tests rather than allowing it to emerge accidentally from initialization.

For instance, if the starting point counts as visited, Part 2’s seen set should contain it before processing the first move. If it does not count, initializing the set differently may be appropriate. That single choice can change the result for a short route, so a targeted test is more valuable than a large example whose behaviour is harder to inspect.

Tests are also a way to preserve the reasoning behind a design. A test with two sequences that collapse to the same Part 1 summary records exactly why Part 2 needs an ordered source. If a future refactor replaces that source with a set, the test can catch the mistake.

## Watch for other versions of the same trap

The set example is simple, but the underlying issue appears whenever Part 2 asks for a property that depends on information Part 1 discarded.

Suppose Part 1 asks for the final position after a series of moves, while Part 2 asks for the position farthest from the origin at any point. The final position alone cannot reveal an earlier peak. Reuse the step-by-step position updates, and let Part 2 track the maximum distance as it goes.

Suppose Part 1 asks for the final sum of a list, while Part 2 asks when the running total first reaches a target. The sum is an appropriate answer to Part 1, but the intermediate totals matter to Part 2. Share the parsing and iteration; do not make the final sum the only output available.

Suppose Part 1 asks whether a collection contains a particular kind of item, while Part 2 asks which such item appears earliest. A Boolean answer has compressed many possible inputs into the same result. To answer the second question, preserve the relevant items in encounter order, or inspect them in order and stop at the first match.

These examples point to a practical rule: identify the operation that loses information. Parsing input usually does not lose much. Updating a state step by step often preserves useful detail. Converting a sequence into a set, count, maximum, Boolean, or final total may be the irreversible step. Reuse freely before that point; after it, verify that the discarded details are irrelevant.

## A quick decision process

When Part 2 arrives, write down its requested answer in concrete terms. Does it ask for a final state, or something that happens along the way? Does it care about order, first occurrence, distance, repetition, or the path taken? Then list what your Part 1 result preserves and what it throws away.

If Part 2 needs something missing from that result, look upstream. Can you reuse a parser, a state transition, or an ordered stream of events? Prefer sharing the logic that generates the relevant facts, then let each part summarize those facts differently. This often avoids both extremes: duplicating a whole solution and trying to force an unsuitable Part 1 summary to do a new job.

Finally, test the boundary between the two parts with inputs that have the same Part 1 summary but different Part 2 answers. If your implementation can distinguish them, it is using the information Part 2 needs. If it cannot, the fix is probably not a more elaborate condition on the summary. It is to preserve the missing information earlier.

Part 1 is a useful starting point, but its answer is not automatically a useful intermediate representation. Reuse the work that still contains the evidence. When order matters, keep order. When a first event matters, inspect events as they happen. And when a summary has thrown away exactly what the next question asks for, step back one layer and reuse the process that produced it instead.

## Further reading

[Advent of code 2026 day 3](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-3/) · [Advent of code 2026 day 1](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-1/)
