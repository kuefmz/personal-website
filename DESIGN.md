# Design of jeniferciuciukiss.com

Read this before changing a page. Tokens are at the top of `src/styles/global.css`.

## Idea

The home page reads like the figures section of a paper written by a person: one timeline of real
work, a sentence with live counts, then three results drawn as charts. Every number has a source.

## Decisions

| What | Choice | Why |
| --- | --- | --- |
| Typeface | Recursive (sans and mono) | One family that runs from handwriting-like to code, for someone who both teaches people and writes software. Headings use its half-casual cut, data uses its mono. SIL Open Font License, files in `public/fonts`. |
| Ground | Flat pink field on top, white below | Warmer lighter version of the magenta already in the JK logo. No gradients, no glass. |
| Ink | Navy | The background colour of the JK logo. |
| Data colour | Magenta for Jenifer's own work, grey-violet for anything compared with it | One meaning per colour. Bars and dots are always labelled as well. |
| Sizes | Seven, `--t-xs` to `--t-2xl` | Replaced more than thirty. Nothing is smaller than 13px. |
| Corners | 6px controls and pictures, 2 to 4px marks | |
| Motion | Colour changes and a small press | Nothing hides, slides in or counts up. |

## Rules for numbers

- Papers, projects, articles, tools and topics are counted from `src/content` at build time.
- Everything else lives in `src/data/numbers.ts` with the page it comes from. No source, no number.
- Show the results that did not go well too (Advent of Code, day 3).
- Update `timeline` in `src/data/numbers.ts` when a job or degree changes, together with `src/data/site.ts`.

## Not used

Rows of statistic tiles, logo marquees, uppercase mono labels, numbered lists for decoration,
gradients, count-up animations.
