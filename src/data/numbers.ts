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
  { name: "Parquery", role: "Data scientist", kind: "work", start: month(2022, 2), end: month(2022, 9), dates: "Feb to Aug 2022" },
  { name: "Sense6", role: "ML and data engineer", kind: "work", start: month(2022, 9), end: month(2024, 6), dates: "Sep 2022 to May 2024" },
  { name: "Le Wagon", role: "Data science teacher", kind: "work", start: month(2022, 10), dates: "since Oct 2022" },
  { name: "PhD in AI", role: "UPM, part-time", kind: "study", start: month(2023, 10), dates: "since Oct 2023" },
  { name: "UBS", role: "Data and AI automation", kind: "work", start: month(2026, 7), dates: "since Jul 2026" },
];

export const timelineStart = 2017;

// "More than 100 career changers": Le Wagon entry in src/data/site.ts and the CV.
export const studentsTaught = "100+";

// Assessing the Overlap of Science Knowledge Graphs (2024), section 4 and figure 5.
export const overlap = {
  href: "/publications/assessing-skg-overlap/",
  papers: 108555,
  categories: 12642,
  sameName: 11920,
  remaining: 722,
  proposed: 72,
  confirmed: 71,
};

// A methodology for research software classification (2022), abstract.
export const f1 = {
  href: "/publications/research-software-classification-thesis/",
  before: 36,
  test: 76,
  crossValidation: 92,
};

// Runtime for both parts, from the results table of each article. Microseconds.
export const adventOfCode = [
  { day: 1, href: "/blog/advent-of-code-2026-day-1/", mine: 544.4, chatgpt: 540.4, mineLabel: "544 µs", chatgptLabel: "540 µs" },
  { day: 2, href: "/blog/advent-of-code-2026-day-2/", mine: 120, chatgpt: 136, mineLabel: "120 µs", chatgptLabel: "136 µs" },
  { day: 3, href: "/blog/advent-of-code-2026-day-3/", mine: 37_900_000, chatgpt: 35_500, mineLabel: "37.9 s", chatgptLabel: "35.5 ms" },
] as const;
