---
title: "Day 3: Counting Squares in a Forest"
description: "How bit masks, sets, and a unique starting corner changed the work needed to count squares."
publishedAt: 2026-12-03
tags: ["Advent of Code", "Python", "Algorithms"]
category: "AI Engineering"
draft: false
---

Day 3 asked us to count squares whose corners all land on trees in a grid. Part 1 only allowed grid-aligned squares. Part 2 also accepted rotated squares.

## Where the solutions differ

For Part 1, my solution looks for two trees on the same row and checks the corresponding corners below them. ChatGPT encodes each row as an integer bit mask. For each pair of rows, it intersects their masks to find columns with a tree in both rows. A shift by the distance between the rows lines up candidate corners, and a bit count gives the number of squares.

For Part 2, both of us rotate a side vector by 90 degrees to locate the other two corners. My script tries both directions for every ordered pair of trees and stores completed squares in a set. It keeps the input coordinates in a list, which means each corner lookup can scan the list. ChatGPT indexes the tree coordinates in a set and starts each square at its top corner, choosing the top-left corner for grid-aligned squares. That gives it one way to count each square and removes the need to store completed squares.

## Results

| Input | Part 1 | Part 2 |
| --- | ---: | ---: |
| Example | 5 | 6 |
| Actual | 340 | 1353 |

The actual map was 141 × 141 with 1,401 trees. My script had 68 nonblank lines and ChatGPT’s had 32. In Part 2, checking two potential corners for every pair of trees gives my script a worst-case O(T³) search after parsing, where *T* is the tree count. ChatGPT’s search uses expected constant-time membership checks and is O(T² + TH) after parsing, where *H* is the grid height. The extra TH term accounts for scanning row buckets, including empty rows. Its lookup structures use O(T + H) space after parsing. My Part 2 solver uses O(T + S) extra space, where *S* is the number of squares it stores.

| Metric | My solution | ChatGPT’s solution |
| --- | ---: | ---: |
| Runtime for both parts and inputs | 37.9 s | 35.5 ms |
| Peak Python allocation | 479.4 KiB | 208.0 KiB |

These figures come from CPython 3.12.16 with startup excluded. The runtime compares one timed run of my script with the median of five runs of ChatGPT’s script. I measured peak Python allocation separately with `tracemalloc`.

The most useful change for me is to look at the operation inside the nested loop. A repeated membership check in a list can turn a pair search into a cubic one. Choosing one starting corner per square also means there’s nothing to deduplicate afterward.

[Compare both Day 3 scripts on GitHub.](https://github.com/kuefmz/aoc_2026/tree/main/day3)
