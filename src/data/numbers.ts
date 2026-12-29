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
export const timeline: TimelineItem[] = [
  { name: "BSc Computer Science", role: "ELTE, Budapest", kind: "study", start: month(2017, 9), end: month(2021, 9), dates: "Sep 2017 to Aug 2021" },
  { name: "Ericsson", role: "Software and ML engineer", kind: "work", start: 2019, end: 2022, yearsOnly: true, dates: "2019 to 2021" },
  { name: "MSc Data Science", role: "ELTE and UPM", kind: "study", start: month(2020, 9), end: month(2022, 8), dates: "Sep 2020 to Jul 2022" },
  { name: "UPM", role: "Research assistant", kind: "work", start: 2021, end: 2023, yearsOnly: true, dates: "2021 to 2022" },
  { name: "Parquery", role: "Data science intern", kind: "work", start: month(2022, 2), end: month(2022, 9), dates: "Feb to Aug 2022" },
  { name: "Sense6", role: "ML and data engineer", kind: "work", start: month(2022, 9), end: month(2024, 6), dates: "Sep 2022 to May 2024" },
  { name: "PhD in AI", role: "UPM, part-time", kind: "study", start: month(2023, 10), dates: "since Oct 2023" },
  { name: "UBS", role: "Data and AI automation", kind: "work", start: month(2026, 7), dates: "since Jul 2026" },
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

// https://github.com/kuefmz/aoc_2026, commit f3d802f: lines in dayN/mysol.py and dayN/aisol.py that are
// not blank. The run times in the text are in /blog/advent-of-code-2026-day-3/.
export const adventOfCode: { day: number; mine?: number; chatgpt: number }[] = [
  { day: 1, mine: 38, chatgpt: 19 },
  { day: 2, mine: 66, chatgpt: 31 },
  { day: 3, mine: 68, chatgpt: 32 },
  { day: 4, chatgpt: 50 },
  { day: 5, chatgpt: 54 },
  { day: 6, chatgpt: 99 },
  { day: 7, chatgpt: 112 },
  { day: 8, chatgpt: 39 },
  { day: 9, chatgpt: 138 },
  { day: 10, chatgpt: 129 },
  { day: 11, chatgpt: 73 },
  { day: 12, chatgpt: 125 },
];

// Countries: Hungary, Spain and Switzerland (education and work entries in src/data/site.ts).
export const life = { countries: 3 };
