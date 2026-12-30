---
title: "I Needed 14 Minutes, ChatGPT Needed One. Our Code Was Equally Fast"
description: "Advent of Code 2026, day 1: my Python solution against ChatGPT's. Same speed, half the code, and a test that shows when the difference starts to matter."
seoTitle: "Advent of Code 2026 Day 1: Python vs ChatGPT"
publishedAt: 2026-12-02
updatedAt: 2026-12-30
tags: ["Advent of Code", "Python", "ChatGPT", "Benchmarking"]
category: "AI Engineering"
draft: false
---

On day 1 of Advent of Code 2026 I solved both parts in about 14 minutes. ChatGPT needed about one. Then I measured the two programs, and they were equally fast: 544 against 540 microseconds.

So is there anything to learn from the shorter solution? Yes, but you only see it when the list gets longer.

*This article explains how both of us solved the puzzle. If you still want to solve it yourself, do that first.*

## The puzzle

You get a long list of IDs. Part 1 asks for the three that appear most often, multiplied with each other. Part 2 asks the same for the three that appear least often.

## My solution: count, sort, take three

I counted the IDs in a dictionary, sorted all of them by how often they appear, and took three from the end. In short, it does this:

```python
counts = {}
for line in file:
    line = line.rstrip("\n")
    if line not in counts:
        counts[line] = 1
    else:
        counts[line] += 1

ordered = sorted(counts.items(), key=lambda x: x[1])
top_three = ordered[-3:]
```

It's correct and easy to read. For part 2, I copied the function and took three from the other end.

## ChatGPT's solution: never sort at all

```python
from collections import Counter
from heapq import nsmallest

counts = Counter(int(line) for line in file if line.strip())
top_three = counts.most_common(3)
bottom_three = nsmallest(3, counts, key=counts.__getitem__)
```

`Counter` replaces my whole loop. `most_common(3)` and `nsmallest(3, ...)` go through the IDs once and only remember the best three so far. All the others are never put in order, because nobody asked for that.

## The numbers

| | Me | ChatGPT |
| --- | ---: | ---: |
| Time to write it | about 14 minutes | about 1 minute |
| Runtime, both parts and both inputs | 544.4 µs | 540.4 µs |
| Peak memory | 67.3 KiB | 50.3 KiB |
| Lines that are not blank | 38 | 19 |

ChatGPT's version is half as long and needs a quarter less memory. The writing times are only what happened in this session. I didn't measure them under equal conditions.

But the runtime is a tie. My input had 2,012 lines and only 500 different IDs. Sorting 500 things is so quick that reading the file takes most of the time.

## When does it start to matter?

The notebook for this article compares only the step where we differ, on generated lists that get longer. That's the picture above.

| Different IDs | Sort all of them | Keep only three |
| ---: | ---: | ---: |
| 500 | 0.05 ms | 0.03 ms |
| 50,000 | 12 ms | 2 ms |
| 200,000 | 63 ms | 11 ms |

At 200,000 different IDs, sorting everything takes about five times as long. If that runs once a day, it still doesn't matter. If it runs for every visitor of a website, it does.

## What I take with me

**Ask how much of the result you really need.** If you sort a list and then take the first three, you did work that you throw away. In Python, `heapq.nlargest`, `heapq.nsmallest` and `Counter.most_common` are made for this.

**Measure with the size you will really have.** With my puzzle input alone, I could have said that both solutions are equally good. With the larger lists alone, I could have said that mine is slow. Both are true, for different data.

On [day 3](/blog/advent-of-code-2026-day-3/) the difference was not a tie at all: 38 seconds against 0.04. All days are in [the series](/blog/advent-of-code-2026/), and [both programs are on GitHub](https://github.com/kuefmz/aoc_2026/tree/main/day1).

<small>Measured with CPython 3.12.16: the median of nine batches of 250 runs, without the start of Python. Memory is the median of five runs with `tracemalloc`. The longer lists were measured separately on another computer, so compare them only with each other.</small>
