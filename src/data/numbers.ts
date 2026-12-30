// Every figure on the home page that is not counted from the content folders.
// Each one names the public page it comes from. Do not add a number without a source.

export interface TimelineItem {
  name: string;
  role: string;
  kind: "work" | "study";
  /** Decimal years. September 2017 is 2017 + 8 / 12. */
  start: number;
  /** Leave out for something that is still going on. */
  end?: number;
  /** Set when only the years are public, so the bar shows whole calendar years. */
  yearsOnly?: boolean;
  dates: string;
}

const month = (year: number, m: number) => year + (m - 1) / 12;

// Months are from the public CV (/assets/jenifer_tabita_ciuciu_kiss_cv.pdf).
// Ericsson and the UPM assistantship are only given as years, in src/data/site.ts.
// UBS: Jenifer gave the year 2024. The CV says 07/2026, which is wrong.
export const timeline: TimelineItem[] = [
  { name: "BSc Computer Science", role: "ELTE, Budapest", kind: "study", start: month(2017, 9), end: month(2021, 9), dates: "Sep 2017 to Aug 2021" },
  { name: "Ericsson", role: "Software and ML engineer", kind: "work", start: 2019, end: 2022, yearsOnly: true, dates: "2019 to 2021" },
  { name: "MSc Data Science", role: "ELTE and UPM", kind: "study", start: month(2020, 9), end: month(2022, 8), dates: "Sep 2020 to Jul 2022" },
  { name: "UPM", role: "Research assistant", kind: "work", start: 2021, end: 2023, yearsOnly: true, dates: "2021 to 2022" },
  { name: "Parquery", role: "Data science intern", kind: "work", start: month(2022, 2), end: month(2022, 9), dates: "Feb to Aug 2022" },
  { name: "Sense6", role: "ML and data engineer", kind: "work", start: month(2022, 9), end: month(2024, 6), dates: "Sep 2022 to May 2024" },
  { name: "PhD in AI", role: "UPM, part-time", kind: "study", start: month(2023, 10), dates: "since Oct 2023" },
  { name: "UBS", role: "Data and AI automation", kind: "work", start: 2024, yearsOnly: true, dates: "since 2024" },
];

export const timelineStart = 2017;

// Are Scientific Annotations Consistently Represented across Science Knowledge Graphs? (2025),
// table 4 (precision against our hand-checked labels) and section 5.1 (no category shared by all four).
export const annotations = {
  href: "/publications/scientific-annotations-across-skgs/",
  papers: 70,
  agreed: 0,
  precision: [
    { name: "ORKG", percent: 66 },
    { name: "OpenAlex", percent: 39 },
    { name: "OpenAIRE", percent: 35 },
    { name: "Papers with Code", percent: 27 },
  ],
};

// https://orgelia.com/compare/, read on 29 December 2026. Middle price per category in the
// cheapest and the most expensive of three Swiss shops. The shops sell different products.
// The category names are shortened for this page.
export const prices = {
  href: "https://orgelia.com/compare/",
  max: 160,
  rows: [
    { category: "Wellness devices", low: 69.9, high: 129 },
    { category: "Lingerie", low: 29.9, high: 79.9 },
    { category: "Massage oils", low: 21.92, high: 44.9 },
    { category: "Personal care", low: 16.9, high: 39.9 },
    { category: "Games for couples", low: 24.9, high: 32.4 },
  ],
};

// Advent of Code 2026, days 1 to 3 added up. Run times: the results tables in
// /blog/advent-of-code-2026-day-1/, -day-2/ and -day-3/ (544.4 µs + 120 µs + 37.9 s against
// 540.4 µs + 136 µs + 35.5 ms). Lines that are not blank: dayN/mysol.py and dayN/aisol.py in
// https://github.com/kuefmz/aoc_2026, commit f3d802f (38 + 66 + 68 against 19 + 31 + 32).
export const adventOfCode = {
  seconds: { mine: 37.9, chatgpt: 0.04 },
  lines: { mine: 172, chatgpt: 82 },
};

// Countries: Hungary, Spain and Switzerland (education and work entries in src/data/site.ts).
export const life = { countries: 3 };
