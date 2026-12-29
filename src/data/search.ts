// Read from Google Search Console and Google Analytics on 29 December 2026.
// These are fixed figures, not a live feed: replace the whole file when you refresh them.
export const searchFrom = "2026-09-28";
export const searchTo = "2026-12-26";

export const siteCount = 9;

export const searchSites = [
  { name: "This website", domain: "jeniferciuciukiss.com", clicks: 149, impressions: 31748 },
  { domain: "orgelia.com", href: "/projects/orgelia/", clicks: 126, impressions: 7210 },
  { domain: "movereclinic.com", href: "/projects/movere-clinic/", clicks: 41, impressions: 696 },
  { domain: "websiteli.ch", href: "/projects/websiteli/", clicks: 38, impressions: 17606 },
];

// The other five of the nine, counted together.
export const otherSites = { count: 5, clicks: 89, impressions: 3752 };

// Google Analytics, active users on this domain in the same period.
export const visitors = 788;

// Clicks from Google to all nine sites. December runs to the 26th.
export const clicksByMonth = [
  { month: "2026-07", clicks: 4 },
  { month: "2026-08", clicks: 24 },
  { month: "2026-09", clicks: 29 },
  { month: "2026-10", clicks: 50 },
  { month: "2026-11", clicks: 162 },
  { month: "2026-12", clicks: 226 },
];
