---
title: "My Code Took 38 Seconds, ChatGPT's 0.04. One Word Made the Difference"
description: "Advent of Code 2026, day 3: why a list instead of a set made my Python solution about 1,000 times slower than ChatGPT's, and how to find this in your own code."
seoTitle: "Advent of Code 2026 Day 3: List vs Set"
publishedAt: 2026-12-03
updatedAt: 2026-12-30
tags: ["Advent of Code", "Python", "Algorithms"]
category: "AI Engineering"
draft: false
---

On day 3 of Advent of Code 2026, my solution and ChatGPT's gave the same answers. Mine needed 37.9 seconds. ChatGPT's needed 35.5 milliseconds, which is about 1,000 times faster.

Most of that comes from one decision that is easy to miss: I kept the trees in a **list**, and ChatGPT kept them in a **set**.

*This article explains how both of us solved the puzzle. If you still want to solve it yourself, do that first.*

## The puzzle

You get a map of a forest and count the squares that have a tree on all four corners. In part 1 the squares are straight. In part 2 they can also be rotated.

My map had 141 × 141 fields and 1,401 trees.

## The same idea, twice

For part 2, both of us had the same idea. Take two trees as one side of the square, turn that side by 90 degrees, and you know where the other two corners must be. Then check if there are trees.

That check is where it goes wrong:

```python
if corner in trees:
```

This line looks the same in both programs. But if `trees` is a list, Python starts at the first tree and compares one after the other until it finds the corner or reaches the end. With 1,401 trees, that is up to 1,401 comparisons. If `trees` is a set, Python goes straight to the right place, however many trees there are.

Once, you would never notice. But this line runs for every pair of trees, and 1,401 trees make almost two million pairs.

The test: with only that one word changed, my program finds the same squares in 0.9 seconds instead of 69. Both times were measured on another, slower computer than the table below. The rest of the distance to ChatGPT comes from the next difference.

## See it grow

The picture above shows the same search twice on generated forests, once with a list and once with a set. When the number of trees doubles, the set version takes about four times as long. The list version gets worse faster than that, because there are more checks **and** each check is slower.

That's why such code survives testing. With 50 trees both are instant.

## The next difference: count each square once

A square has four corners, so you can find it from each of its sides. I let my program find it several times and kept the finished squares in a set to remove the duplicates.

ChatGPT made a rule instead: a square may only be found from its top corner. Then there is nothing to remove, and nothing to remember. For part 1 it went further and stored each row of the map as one large number, so that a single operation compares two whole rows.

## The numbers

| | Me | ChatGPT |
| --- | ---: | ---: |
| Runtime, both parts and both inputs | 37.9 s | 35.5 ms |
| Peak memory | 479.4 KiB | 208.0 KiB |
| Lines that are not blank | 68 | 32 |

## Check your own code for this

Search for `in` inside a loop, then look at what stands to the right of it. If it's a list that is longer than a few dozen items and you only ask whether something is there, write this once before the loop:

```python
trees = set(trees)
```

The items must be hashable, so tuples work and lists don't. And a set forgets the order and the duplicates, so keep the list as well if you need them.

This is not only a puzzle problem. "Is this customer already in the import?" or "have we seen this invoice number?" is the same line of code, with your data.

[Both programs are on GitHub](https://github.com/kuefmz/aoc_2026/tree/main/day3), and the other days are in [the series](/blog/advent-of-code-2026/). Do you have a script that got slower every month? [Tell me what it does](/contact/#project-request).

<small>Measured with CPython 3.12.16, without the start of Python: one run of my program, and the median of five runs of ChatGPT's. Memory was measured separately with `tracemalloc`.</small>
