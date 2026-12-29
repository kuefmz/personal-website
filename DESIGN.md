# Design of jeniferciuciukiss.com

Read this before changing a page. Tokens are at the top of `src/styles/global.css`.

## Idea

The home page reads like the figures section of a paper written by a person: one timeline of real
work, a sentence with live counts, then three results drawn as charts. Every number has a source.

## Decisions

| What | Choice | Why |
| --- | --- | --- |
| Typeface | Recursive (sans and mono) | One family that runs from handwriting-like to code, for someone who both teaches people and writes software. Headings use its half-casual cut, data uses its mono. SIL Open Font License, files in `public/fonts`. |
| Ground | White paper, a light grey for the results section | The page is the paper. An earlier pink field was too loud. No gradients, no glass. |
| Ink | Navy | Reads as pen ink, softer than black. |
| Highlighter | Yellow, only behind live counts, open jokes and one footer link | Marks a figure the way you would on a printout. Never a background or a chart colour. |
| Data colour | Ballpoint blue for Jenifer's own work, grey for anything compared with it | One meaning per colour. Bars and dots are always labelled as well. |
| Logo | The hand-drawn JK with a pink graph, with the name beside it | The only pink on the page. `public/images/logo.webp` and `logo-on-dark.webp` are swapped by theme in `BrandMark.astro`. |
| Sizes | Seven, `--t-xs` to `--t-2xl` | Replaced more than thirty. Nothing is smaller than 13px. |
| Corners | 6px controls and pictures, 2 to 4px marks | |
| Motion | Colour changes and a small press | Nothing hides, slides in or counts up. |

## Rules for numbers

- Papers, projects, articles, tools and topics are counted from `src/content` at build time.
- Everything else lives in `src/data/numbers.ts` with the page it comes from. No source, no number.
- Show the results that did not go well too (Advent of Code, day 3).
- Update `timeline` in `src/data/numbers.ts` when a job or degree changes, together with `src/data/site.ts`.

## Jokes

Dad jokes sit behind a small asterisk (`src/components/Joke.astro`), plus the 404 page, the thank-you page,
the theme button tooltip and the browser console. One per section at most, never about an employer.
`data-nosnippet` keeps them out of search results.

## Search

- Titles up to 60 characters: set `seoTitle` when an article title is longer. Descriptions up to 160.
- Screenshots are WebP, 1280px wide. The social preview is `public/images/og-default.png`, made from `scripts/og-image.html`.

## Not used

Rows of statistic tiles, logo marquees, uppercase mono labels, numbered lists for decoration,
gradients, count-up animations.
