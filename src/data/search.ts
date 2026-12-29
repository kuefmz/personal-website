// Read from Google Search Console and Google Analytics on 29 December 2026.
// These are fixed figures, not a live feed: replace the whole file when you refresh them.
// Only sites without a client are named. The others are counted together.
export const searchPeriod = "28 September to 26 December 2026";

export const siteCount = 9;

export const searchSites = [
  { name: "This website", clicks: 149, impressions: 31748 },
  { name: "Orgelia", href: "/projects/orgelia/", clicks: 126, impressions: 7210 },
  { name: "Slap AI", href: "/projects/slap-ai/", clicks: 77, impressions: 1564 },
  { name: "Websiteli", href: "/projects/websiteli/", clicks: 38, impressions: 17606 },
  { name: "Five others", clicks: 53, impressions: 2884 },
];

// Google Analytics, active users on this domain in the same period.
export const visitors = 788;

// Clicks from Google to all nine sites. December runs to the 26th.
export const clicksByMonth = [
  { month: "Jul", clicks: 4 },
  { month: "Aug", clicks: 24 },
  { month: "Sep", clicks: 29 },
  { month: "Oct", clicks: 50 },
  { month: "Nov", clicks: 162 },
  { month: "Dec", clicks: 226 },
];
