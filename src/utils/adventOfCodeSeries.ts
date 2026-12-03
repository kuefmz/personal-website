export const adventOfCodeSeriesId = "advent-of-code-2026";

export function adventOfCodeDay(id: string): number | undefined {
  const match = /^advent-of-code-2026-day-(\d+)$/.exec(id);
  return match ? Number(match[1]) : undefined;
}
