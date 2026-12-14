---
title: "How to pick a Python benchmark that exposes repeated work"
description: "A benchmark is most useful when it tests a specific suspicion. If a loop scans a growing list for every new item, the concern is not simply that the code…"
publishedAt: "2026-12-14"
tags: ["Python", "Data engineering"]
category: "Engineering"
---

## Start with a question, not a stopwatch

A benchmark is most useful when it tests a specific suspicion. If a loop scans a growing list for every new item, the concern is not simply that the code “feels slow.” It is that each item may trigger work proportional to the number of items already seen. On a small example, that repeated work can be hard to notice; on a carefully chosen family of inputs, it becomes easier to measure.

A duplicate detector makes a compact example. One implementation keeps a list of values already encountered and checks each new value against it. Another keeps a set. Both can return the same answer, but their work patterns differ: a list membership test may inspect many earlier values, while a set is designed for membership checks without scanning the entire collection in the ordinary case.

The benchmark should reveal that difference, not merely produce a time. Before running anything, write down the expected result and the suspected source of cost. For this example, ask: what happens as the number of distinct values grows when the duplicate is placed at the end? Then ask whether moving the duplicate near the beginning changes the result. Those two questions help separate repeated scanning from early exit.

## Build a family with a known answer

Use inputs that grow in a controlled way and have an answer you can verify. For example, create lists containing 1,000, 2,000, and 4,000 distinct integers, then append a repeat of the first integer to each list. The expected result is always True, and the duplicate appears only after all the distinct values have been processed.

Here is a simple way to construct one case:

    values = list(range(size))
    values.append(0)

Make each list before starting the timer. If list construction is included in the measurement, the benchmark combines two kinds of work: generating the data and detecting the duplicate. That can obscure the cost you are trying to isolate. Keeping setup outside the timed section makes the question clearer.

Test correctness separately from speed. Run each implementation once on each input and confirm that it returns True. Also try a list with no duplicate and check for False. A benchmark that is fast because it answers incorrectly is not useful. Small hand-built cases can help catch mistakes, including an empty list, a single value, and a duplicate at the first or last position.

For example, the list-based approach can be written as:

    def has_duplicate_scan(values):
        seen = []
        for value in values:
            if value in seen:
                return True
            seen.append(value)
        return False

The set-based version has the same outer structure:

    def has_duplicate_set(values):
        seen = set()
        for value in values:
            if value in seen:
                return True
            seen.add(value)
        return False

The implementations are intentionally similar. That makes it easier to attribute a timing difference to the membership structure rather than to unrelated changes in control flow.

## Measure the work that matters

Use a timing tool suited to repeated measurements, such as Python’s timeit module, and run the benchmark on the same machine under the same conditions. For each size and implementation, collect several measurements and use the median rather than relying on one reading. A single result can be affected by background activity or other short-lived variation.

A useful pattern is to time a function call with the input already prepared. Conceptually, repeat “call the detector on this existing list” many times, then divide the measured duration by the number of calls. Choose enough repetitions to make the measurement meaningful, but avoid making a slow case so long that it dominates the experiment. If the largest list takes noticeably longer, reduce the repetition count for all cases or use a timing setup that lets you specify it consistently.

Keep the benchmark script simple. Do not print inside the timed function, rebuild the list for each call, or run unrelated analysis in the measured section. Printing and setup introduce extra work that can overwhelm or distort the operation under study. If you want to compare multiple versions, use the same inputs and the same measurement method for each.

Record more than the final timing. Note the input size, duplicate position, implementation, repetition count, and median duration. A small table is enough. The point is not to create a polished performance report; it is to make the result reproducible and interpretable. If you change the code or the test conditions, you can then tell which change may explain a different outcome.

## Read scaling, not just the fastest number

Compare how time changes as input size doubles. In the late-duplicate list detector, every distinct value is checked against the values already stored in the list. The first value requires little searching, later values may require longer searches, and the final duplicate requires a scan through the accumulated values. Across the whole input, the number of comparisons can grow roughly with the square of the input size.

That does not mean every measurement will show an exact fourfold increase when the size doubles. Real timings include constant costs, interpreter overhead, timer resolution, and variation between runs. Smaller cases may be too short for a clear comparison. Look for a recurring pattern across multiple sizes rather than treating one ratio as proof.

For an operation whose work grows approximately linearly, doubling the input tends to make the measured work grow by a factor nearer two once fixed overhead is small. For work that grows approximately quadratically, the factor tends toward four. These are guides for interpreting a trend, not promises about exact stopwatch readings. The 1,000-to-2,000 comparison may look different from the 2,000-to-4,000 comparison, especially when measurements are short.

The set-based detector still processes each value, so it has work to do as the input grows. Its membership checks are not equivalent to a full scan of all earlier values in the ordinary case, which is why it is a useful comparison. Avoid claiming that a set makes every operation constant-time in every circumstance. For this benchmark, the practical question is narrower: does replacing repeated list membership checks change the observed scaling for these inputs?

## Move the duplicate to test early exit

Now build a second family in which the duplicate appears near the beginning. For example, use a list beginning with two copies of the same value, followed by the remaining distinct integers. The expected answer remains True, but both detectors can stop after examining only a small prefix.

This case explains why a puzzle-sized example can make a list scan seem instant. If the first repeated value is found immediately, the function returns before it has examined most of the input. A benchmark containing only early duplicates measures that shortcut, not the cost of processing a long run of distinct values.

Keep the early-duplicate case separate from the late-duplicate case. If you mix them into one average, the result can hide the contrast. Name the cases according to their structure, such as “duplicate near start” and “duplicate at end,” and report their results separately. You can also add a no-duplicate case. In that case, both implementations must finish examining the entire list, which provides another way to study the cost of processing all distinct values.

The comparison is especially informative when the code is unchanged and only the input arrangement differs. If the late case grows much more sharply than the early case for the list implementation, early exit is a plausible part of the explanation. If both cases are similarly slow, inspect the benchmark setup and the implementation before drawing a conclusion.

## Measure memory and keep the comparison fair

Time is not the only trade-off. A set stores its own collection of values, so compare memory if that matters for the program you are evaluating. Python’s tracemalloc module can help measure allocations made while running code, but interpret its figures as traced Python memory, not as a complete measure of every aspect of process memory. Measure each implementation in a controlled, separate run, and avoid including the input list in one result but not the other.

The list-based version also stores a “seen” collection, so do not compare a set against a version that stores nothing. Both detectors retain prior values; the key difference is the data structure and the cost of membership checks. If the values themselves are already present in the input, remember that the auxiliary collection generally holds references to those objects rather than creating an entirely independent copy of every integer. The exact memory result still depends on implementation details and measurement method.

Keep the benchmark fair in other ways too. Use the same Python interpreter and machine for both versions, avoid running heavy unrelated tasks at the same time, and do not compare a warmed-up run of one implementation with a single cold run of the other. If results vary substantially, repeat the measurements and investigate the source of variation rather than selecting the most flattering number.

## Turn the result into a useful decision

A benchmark should guide a decision, not dictate one. If the set-based version shows a gentler growth pattern on late-duplicate and no-duplicate inputs, and its memory use is acceptable for the application, it is a strong candidate when membership checks are frequent. If the input is always tiny or duplicates are typically found immediately, the simpler list-based version may be entirely adequate. The benchmark clarifies the trade-off; it does not decide how much speed or memory matters to a particular program.

Finally, connect the synthetic test to real usage. Check whether actual inputs resemble the late-duplicate, early-duplicate, or no-duplicate case. Consider typical sizes as well as large ones. A data structure that wins clearly at 4,000 values may offer little practical benefit at a size far below that, while a pattern of steadily growing input may make the difference important.

The core method is straightforward: state the suspected repeated work, construct inputs that expose it, verify the answer, time only the operation of interest, compare several sizes, and test how input position changes the outcome. Doubling the input twice is not a magic proof. It is a disciplined way to make hidden work visible—and to distinguish a genuinely efficient path from one that only looks fast when it gets to stop early.

## Further reading

[Advent of code 2026 day 3](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-3/) · [Advent of code 2026 day 1](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-1/)
