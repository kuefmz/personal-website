---
title: "How to compare AI and human Advent of Code solutions fairly"
description: "A stopwatch tells you who submitted first. It says little about who can explain the solution tomorrow, repair it when the rules change, or spot a mistake in…"
publishedAt: "2026-12-14"
tags: ["AI", "Advent of Code"]
category: "Engineering"
---

## Measure more than the finish time

A stopwatch tells you who submitted first. It says little about who can explain the solution tomorrow, repair it when the rules change, or spot a mistake in a plausible-looking answer. If you compare a person’s Advent of Code solution with one produced by an AI assistant, “fastest” is only one possible result—and often not the most useful one.

A fair comparison starts by deciding what you want to learn. Are you comparing time to a correct answer, code quality, debugging skill, or how well each solver understands the algorithm? Those are different questions. A model might produce a working implementation quickly but need several corrections. A person might take longer to write code yet notice an edge case before running it. One overall score can hide those differences.

Write down the comparison criteria before beginning. A practical set might include elapsed time, active editing time, correctness on the supplied examples, correctness on additional tests, number of incorrect submissions, and ability to explain the approach. Keep the measures separate rather than combining them into a single winner’s score. If you do create a summary score, show how it is calculated and report the underlying results as well.

## Make the starting conditions equivalent

Choose a puzzle and define the rules of the comparison in advance. Give both solvers the same problem statement, examples, input file, programming language, runtime, and editor or execution environment. If one solver can consult documentation, the other should have the same permission. If external help is not allowed, specify what counts as help: documentation, search, a second person, or another AI system.

The AI setup needs its own description. Record the model or tool used, the prompt, any system instructions you control, and whether the assistant may run code. Note whether it can see the puzzle’s full input or only the statement and examples. These details affect what the tool can do, so omitting them makes the result harder to interpret. They do not make the comparison meaningless; they tell readers what was actually compared.

For a human solver, clarify the corresponding conditions. Is the person allowed to use their usual editor, snippets, or personal notes? Are they solving under a time limit? Is discussion allowed? Do not quietly give one side a familiar setup and the other an unfamiliar one. If identical conditions are impossible—for example, because an AI tool has an integrated code runner—record the difference and avoid treating the result as a controlled head-to-head race.

Use the same clock rules for both. Elapsed time can include reading, planning, waiting for a response, compiling, and debugging. Active editing time can exclude pauses, but define what counts as a pause and apply the definition consistently. Keep both figures. A ten-second generation followed by twelve minutes of debugging belongs in the record as a short generation time and a much longer completion time.

## Save the first runnable version

Before either solver sees the other’s code or receives feedback, save the first runnable attempt. Include the code, the time, the test result, and any notes about what the solver believed the algorithm was doing. This gives the comparison a baseline. Without it, a polished final answer can make the route to correctness look simpler than it was.

Define “runnable” before starting. It might mean that the program launches and produces output for the example, even if that output is wrong. Or it might mean that the program compiles and handles the expected input format. Either definition can work; changing it after seeing the results cannot.

Use the puzzle’s examples as an initial check, not as proof of correctness. For an illustrative group-counting puzzle, suppose the input contains answers separated into groups by blank lines. A program might correctly count answers in the published example while accidentally carrying a count from one group into the next. A second test with two small groups—one containing a single answer and another containing a different answer—can expose that state-reset bug. Add a test with consecutive blank lines if the input format or parsing rules make that case relevant.

Make the tests visible to both solvers. If you add private tests, add them only after the first version is saved, and explain why they were chosen. A hidden test can be useful for evaluating generalization, but it should not become an unexplained surprise that only one side encounters.

## Score a change request

After both solvers have handled the example, introduce one clearly stated change. For instance: “Duplicate records now count only once per group.” The point is not to catch either solver out; it is to see how each adapts when an assumption changes.

Before editing, ask each solver to identify where a group begins, where its state resets, and what data structure or rule would change. This brief explanation helps distinguish understanding from a patch that happens to pass one test. Then give both the same updated requirement and the same opportunity to run tests.

Record how many tests fail after the change, how many edits are made, and how long it takes to reach a correct result. Also preserve the failed example and the corrected version. A test such as a group containing “A, A” can make the new rule concrete: if duplicates count only once, that group should contribute one distinct record, not two. The exact expected output depends on the puzzle’s full rules, so state those rules alongside the test rather than relying on an ambiguous shorthand.

A change request should be small enough that its effect is interpretable. If you alter the input format, add a new constraint, and change the scoring rule at once, a failure will be difficult to attribute. One change at a time makes the exercise more informative. You can run a second round with another change, but report each round separately.

## Separate correctness, speed, and explanation

Keep a results table with separate columns for elapsed time, active editing time, incorrect submissions, tests passed, and explanation quality. For the last measure, use a short rubric rather than an impressionistic label. For example, award a point for identifying the relevant state, a point for describing how it is updated, and a point for explaining why the edge case is handled. Share the rubric before the comparison.

Explanation quality is not a claim about what a solver “really understands.” It is an observable result: can the solver describe the code’s key steps, identify an important assumption, and predict what happens on a new small input? Ask both to answer the same questions without rewriting the solution first. For the group example, ask what happens when a blank line appears, when the input ends immediately after a group, or when the same record appears twice under the changed rule.

Correctness also needs more than one measure. Passing the published example is useful, but an implementation can overfit it. Run the same additional tests against both solutions, including boundary cases that follow from the statement. When possible, compare outputs with a simple reference calculation on small inputs. Keep the reference method independent enough that it does not merely repeat the same suspected mistake.

Do not treat code length or elegance as an objective score unless you define what those mean. A shorter program may be harder to maintain; a longer one may make its state more explicit. Instead, name the properties you care about—such as readable control flow, clear naming, or ease of testing—and show examples that support your judgment.

## Make the comparison reproducible

Publish the exact prompt and puzzle text you used, the inputs and tests, the first runnable versions, the final versions, and the timing rules. Include unsuccessful attempts when they help explain a result. A failed example beside the winning approach gives another reader something concrete to reproduce, rather than asking them to trust a summary such as “the AI struggled” or “the human was more careful.”

For privacy or practical reasons, you may not want to share every detail of a human participant’s process. If so, say what is missing and how that limits the comparison. For an AI run, retain enough of the conversation to show what instructions and corrections shaped the code. A final code listing alone cannot reveal whether it was produced in one pass or after repeated debugging.

Repeat the comparison if you want to learn about a pattern rather than a single outcome. A single puzzle can favor a particular language feature, parsing style, or solver’s prior familiarity. Choose several puzzles with different demands, and report each one rather than presenting only the most dramatic result. Repetition does not guarantee a universal conclusion, but it can show whether the same strengths and weaknesses appear across tasks.

The fairest comparison is not necessarily the one with the most elaborate scoring system. It is the one whose conditions are explicit, whose failures remain visible, and whose conclusions match the evidence. A stopwatch can tell you who finished first. A shared test set, preserved first attempts, and a carefully chosen change request can tell you much more: what each solver did well, where each needed help, and how confidently another person can check the result.

## Further reading

[Advent of code 2026 day 1](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-1/) · [Advent of code 2026 day 3](https://jeniferciuciukiss.com/blog/advent-of-code-2026-day-3/)
