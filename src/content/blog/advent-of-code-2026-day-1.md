---
title: "Advent of Code 2026 Day 1: My Python Solution vs. ChatGPT"
description: "A side-by-side comparison of two Python solutions for Advent of Code Day 1, including implementation time, runtime, memory, and algorithmic complexity."
publishedAt: 2026-12-02
tags: ["Advent of Code", "Python", "ChatGPT", "Benchmarking"]
category: "AI Engineering"
draft: false
---

I started solving Advent of Code again, and this year I’m comparing my solutions with ChatGPT’s. On Day 1, I took about 14 minutes to solve both parts in Python. ChatGPT took about one minute of implementation time. I supplied my actual puzzle input and the Part 2 description, which Advent of Code reveals after you answer Part 1 correctly. Those implementation times describe how this session went. I didn’t measure them under identical conditions.

## Two ways to find three IDs

Day 1 asks for the product of the three most frequent IDs in Part 1 and the product of the three least frequent IDs in Part 2. My code streams the input, counts the IDs in a dictionary, and sorts all distinct IDs by frequency. ChatGPT’s final version also streams the input. It uses `Counter.most_common(3)` for Part 1 and `heapq.nsmallest` for Part 2, selecting three entries in each case.

Both scripts run both parts in one command. Each part reads and counts the input afresh, so Part 1 can be implemented and tested independently before Part 2 is available.

## Results

| Metric | My solution | ChatGPT’s solution |
| --- | ---: | ---: |
| Implementation time | About 14 minutes | About 1 minute |
| Runtime for both parts on both inputs | 544.4 µs | 540.4 µs |
| Peak Python memory | 67.3 KiB | 50.3 KiB |
| Total lines | 55 | 27 |
| Nonblank lines | 38 | 19 |
| Worst-case time per part per input | O(n + k log k) | O(n + k) |
| Extra space per part per input | O(k) | O(k) |

Here, *n* is the number of input rows and *k* is the number of distinct IDs. My actual input had 2,012 rows and 500 distinct IDs. Both scripts agreed on all four answers.

| Input | Part 1 | Part 2 |
| --- | ---: | ---: |
| Example | 186276 | 193050 |
| Actual | 118738980 | 151461720 |

I benchmarked the full scripts on CPython 3.12.16 using the median of nine batches of 250 in-process runs, excluding Python startup. Memory is the median peak Python allocation across five runs measured with `tracemalloc`.

The AI version used about 25% less peak Python memory and half as many nonblank lines. Despite the better worst-case time complexity, it finished only about four microseconds faster in this benchmark. The idea I’m taking into the next puzzle is to check whether I need a full sort when I only care about a handful of entries.

[Compare both Python solutions on GitHub.](https://github.com/kuefmz/aoc_2026/tree/main/day1)
