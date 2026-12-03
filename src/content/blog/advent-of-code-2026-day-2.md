---
title: "Day 2: One Shortcut, Two Implementations"
description: "A six-color cycle, a shared greedy shortcut, and a benchmark where the shorter Python script was slightly slower."
publishedAt: 2026-12-02
tags: ["Advent of Code", "Python", "Greedy Algorithms"]
category: "AI Engineering"
draft: false
---

On Day 2, both of us found the same shortcut. The puzzle follows a robot through a repeating cycle of six colors. Each instruction sends it forward to the next waypoint of that color.

## Where the solutions differ

For Part 1, I wrote separate branches for moving ahead, wrapping around, and returning to the same color. ChatGPT expressed those cases with modulo arithmetic. A zero remainder means the robot must travel a full six steps.

Part 2 asks you to pick the longest available move at each step. Both of us realized that the current color always wins when it is available. You can consume all copies of that color together, then consider the other colors in reverse cycle order. After the first move in a group, every remaining copy contributes six steps.

## Results

| Input | Part 1 | Part 2 |
| --- | ---: | ---: |
| Example | 23 | 103 |
| Actual | 3645 | 5887 |

| Metric | My solution | ChatGPT’s solution |
| --- | ---: | ---: |
| Runtime for both parts and inputs | 120 µs | 136 µs |
| Peak Python allocation | 16.9 KiB | 9.5 KiB |
| Nonblank lines | 66 | 31 |
| Time per part | O(n) | O(n) |
| Extra solver space, excluding the input string | O(1) | O(1) |

Here, *n* is the number of instructions. Both scripts load the instruction string, so their total space including input is O(n). The runtime is the median of 100 in-process runs on CPython 3.12.16 with startup excluded. Peak Python allocation was measured in a separate run with `tracemalloc`.

The part worth carrying forward is the grouping idea. Once a choice stays optimal for several consecutive steps, I can account for the whole group with one calculation.

[Compare both Day 2 scripts on GitHub.](https://github.com/kuefmz/aoc_2026/tree/main/day2)
