---
title: "Rehomeo"
description: "A website in four languages for flat and house clearances in Switzerland, where visitors tick the rooms to clear and ask for a quote."
date: "2026-10"
status: "Live website"
category: "Website"
tags: ["Web Development", "Multilingual Websites", "SEO", "Lead Generation"]
technologies: ["Astro", "TypeScript", "HTML", "CSS", "Playwright", "Google Apps Script", "Google Analytics 4", "GitHub Actions", "GitHub Pages"]
featured: true
previewImage: "/images/projects/rehomeo-desktop.webp"
previewImageAlt: "Screenshot of the Rehomeo homepage with a list of rooms to tick"
previewUrl: "https://rehomeo.ch/"
links:
  - label: "Visit Rehomeo"
    href: "https://rehomeo.ch/"
  - label: "View source on GitHub"
    href: "https://github.com/kuefmz/rehomeo"
---

Rehomeo arranges flat and house clearances in Switzerland and picks up single pieces of furniture. The website has one job: help someone say what has to go, and ask for a quote.

## The idea

A clearance starts with deciding what goes and marking it. So the first screen looks like a moving box with a white label. Visitors tick the rooms on the label, and the quote form opens with those rooms already filled in.

## What I built

- A static website in Astro and TypeScript in German, English, French and Italian.
- 15 guides per language, 60 article pages in total.
- A quote form that writes each request to a spreadsheet and sends a notification, without a server of its own. The page confirms a request only after the form endpoint has answered that it was saved.
- Automatic checks for links, page titles, language versions and the form before each release.

## Design choices

The colours come from the subject: cardboard brown, the yellow of removal stickers and the bottle green of the logo. The typeface is a narrow one, because German words such as Haushaltsgegenstände have to fit on a phone.

There are no invented reviews, prices or customer numbers, and no stock photos presented as real jobs.

## Related pages

- [Websiteli](/projects/websiteli/)
- [Contact](/contact/)
