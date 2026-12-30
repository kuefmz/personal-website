# Website Content Guide

This guide explains how to update the website without changing its component code.

## Quick Start

The website requires Node.js 22.12 or newer.

```bash
npm install
npm run dev
```

Open the local address printed by Astro, usually `http://localhost:4321`.

Before publishing changes, run:

```bash
npm run check
npm run build
```

If your computer still uses Node 20 and you do not have `nvm`, you can run Astro temporarily with Node 22:

```bash
npm exec --package=node@22 -- node node_modules/astro/bin/astro.mjs check
npm exec --package=node@22 -- node node_modules/astro/bin/astro.mjs build
```

## Where Content Lives

| Content | Folder or file |
| --- | --- |
| Projects and websites | `src/content/projects/` |
| Publications | `src/content/publications/` |
| Blog posts | `src/content/blog/` |
| Biography, experience, education, skills, and CV section | `src/pages/[...lang]/about.astro` and `src/data/site.ts` |
| Optional standalone profile routes | `experience.astro`, `skills.astro` and `cv.astro` in `src/pages/[...lang]/` |
| Research overview | `src/pages/[...lang]/research.astro` |
| Homepage introduction | `src/pages/[...lang]/index.astro` |
| Contact page | `src/pages/[...lang]/contact.astro` |
| Social links and email | `src/data/site.ts` |
| Downloadable CV | `public/assets/jenifer_tabita_ciuciu_kiss_cv.pdf` |
| Profile photo | `public/images/jenifer-ciuciu-kiss.jpg` |
| Navigation | `navigation` in `src/data/site.ts` |

Files in the three content folders are Markdown. The block between the first two `---` lines is metadata called frontmatter. The text after it is the page content.

File names become URLs. For example:

```text
src/content/blog/my-new-post.md
→ /blog/my-new-post/
```

Use lowercase file names with words separated by hyphens. Do not rename a published file unless you also want its URL to change.

## Translations

The site is in English, German and Hungarian, and the build stops when a translation is missing.

- Text on a page: write it in English inside `t("...")`, then add the same sentence with its translation to `src/i18n/de.json` and `src/i18n/hu.json`.
- A project: add `src/content/projectTranslations/de/<file name>.md` and the same in `hu/`, with `title`, `description`, `status` and the text.
- A publication: the same in `src/content/publicationTranslations/`, with `abstract` and the text.

- A blog post: add `src/content/blogTranslations/de/<file name>.md` and the same in `hu/`, with `title`, `description`, `downloads` and the text. A post needs both languages or neither. Without them it stays in English and is marked with EN in the list. Links go to `/de/...` or `/hu/...` when that page exists.
- The picture, notebook and Excel file of a blog post: the texts are in `notebooks/translations/`. The top of `build.py` and `workbooks.py` explains the format.

To see everything that is missing at once: `I18N_MISSING=missing.txt npx astro build`.

## Pictures and Downloads for a Blog Post

There are two ways.

1. By hand. Put the picture next to the article and add `image: "./my-plot.png"` and `imageAlt: "What it shows"`. Put files into `public/downloads/` and list them:

```yaml
downloads:
  - file: "my-post/analysis.ipynb"
    label: "The notebook"
```

2. With a small notebook. Add a block to `notebooks/figures-2.txt`, then run `python notebooks/build.py my-post-title` and `node notebooks/shoot.mjs my-post-title`. This makes the picture in both themes, the notebook and the CSV file. The top of `build.py` explains the format.

The download links open after a visitor signs up for the newsletter. The files are on a public website, so somebody who knows the exact address can still open them without signing up. Do not put anything confidential there.

## Add a Blog Post

Create `src/content/blog/my-post-title.md`:

```md
---
title: "My post title"
description: "A short summary used on cards and by search engines."
publishedAt: 2026-06-14
tags: ["AI", "Research"]
category: "AI"
draft: false
linkedin: "https://www.linkedin.com/posts/..."
---

Write the introduction here.

## A section heading

Continue the post using normal Markdown.
```

Notes:

- Remove `linkedin` when the post was not originally published on LinkedIn.
- Set `draft: true` to keep an unfinished post out of the website and RSS feed.
- Posts are automatically ordered by `publishedAt`, newest first.
- Future-dated posts are excluded from article routes, the homepage, blog lists, related posts, RSS, and the generated sitemap until their UTC publication date. The deployment workflow rebuilds daily at approximately 06:17 UTC (GitHub schedules can be delayed). A main-branch push or manual workflow run also rebuilds the site. Keep links to scheduled posts out of already-published article bodies until the target is available.
- The newest published post automatically appears on the homepage.
- Use `##` and `###` headings to generate a table of contents on longer posts.
- Optional `seoTitle` and `seoDescription` fields control the search metadata separately from the visible title and summary. Keep both accurate to the article; the author suffix is appended to the SEO title.
- Add `updatedAt: YYYY-MM-DD` for substantive revisions. The article displays that date and uses it for `dateModified`; preserve the original `publishedAt`.
- Link contextual inquiry CTAs to `/contact/#project-request`. Markdown article-body links to the contact route emit `inquiry_cta_click` with `article_path` and `location` in the existing data layer.

## Add a Project or Website

Projects, products, automation concepts, data work, and websites all use the same collection.

Create `src/content/projects/my-project.md`:

```md
---
title: "My project"
description: "A concise explanation of what it is and why it matters."
date: "2026-06-14"
status: "Active project"
category: "Product"
tags: ["AI", "Knowledge Graphs"]
technologies: ["Python", "Astro"]
featured: false
previewImage: "/images/projects/my-project-desktop.webp"
previewImageAlt: "Desktop screenshot of the project"
links:
  - label: "Visit the project"
    href: "https://example.com/"
  - label: "View source"
    href: "https://github.com/example/repository"
---

Explain the problem, context, your role, the approach, technologies, public outcomes, lessons learned, and related links.
```

Valid categories are exactly:

- `Product`
- `Data`
- `Automation`
- `Website`

Projects are ordered by `date` from newest to oldest, with featured projects shown first on the project index.

For website projects, put the live website URL first in `links`. The project card will display a direct **Visit website** link.

The newest project automatically appears on the homepage.

## Add a Publication

Create `src/content/publications/publication-name.md`:

```md
---
title: "Publication title"
abstract: "A short abstract for the publication list."
authors: ["Jenifer Tabita Ciuciu-Kiss", "Co-author"]
date: "2026-06-14"
venue: "Conference or journal"
type: "Conference paper"
keywords: ["Knowledge Graphs", "Research Software"]
featured: true
doi: "https://doi.org/..."
pdf: "/assets/paper-file.pdf"
slides: "/assets/slides-file.pdf"
bibtex: |
  @inproceedings{example2026,
    title={Publication title},
    year={2026}
  }
citation: "Ciuciu-Kiss, J. T. (2026). Publication title."
project: "related-project-file-name"
links:
  - label: "Source repository"
    href: "https://github.com/example/repository"
---

Add a plain-language explanation of the publication here.
```

Valid publication types are:

Publication metadata may also specify `seoTitle` and `seoDescription` for a concise search summary without changing the paper's official title or abstract.

- `Conference paper`
- `Journal article`
- `Workshop paper`
- `Thesis`
- `Report`

To host a PDF on the website:

1. Put it in `public/assets/`.
2. Reference it as `/assets/file-name.pdf`.

The optional `project` value is the related project file name without `.md`. It creates a link from the publication to that project.

Publications are ordered by `date`. The newest publication automatically appears on the homepage.

## Edit the About Me Page

The personal story and page layout are in:

```text
src/pages/about.astro
```

Most paragraphs can be edited directly between `<p>` and `</p>`.

Experience and education data are in:

```text
src/data/site.ts
```

Edit the `experience`, `education`, and `skillGroups` arrays while preserving their braces, commas, and quotation marks.

## Replace the Photo or CV

To replace the profile photo, overwrite:

```text
public/images/jenifer-ciuciu-kiss.jpg
```

Keep the same file name so no code change is needed. A reasonably compressed JPG around 900 pixels wide is sufficient.

To replace the CV, overwrite:

```text
public/assets/jenifer_tabita_ciuciu_kiss_cv.pdf
```

## Edit Contact and Social Links

Open `src/data/site.ts` to update:

- Email
- GitHub
- LinkedIn
- ORCID
- Google Scholar
- ResearchGate
- Website URL

## Contact Form and Newsletter

The static website submits both forms to the Google Apps Script URL configured as
`formsEndpoint` in `src/data/site.ts`.

- Newsletter submissions send JSON with `type: "newsletter"`, `email`, and the `website` honeypot.
- Project submissions send JSON with `type: "form"`, `name`, `email`, `company`,
  `projectStage`, `automationGoal`, `currentTools`, `timeline`, and the `website` honeypot.
- The JSON is sent with a `text/plain` content type so the cross-origin request works from GitHub
  Pages without an Apps Script CORS preflight.
- The Apps Script routes submissions based on `type`.
- The website displays a success message after the browser completes the request.
- The browser uses `no-cors`, so its opaque response cannot confirm server acceptance. The status message describes an attempted send and offers direct email as a fallback. `contact_form_submit_attempt` is an attempt event, not a verified inquiry conversion.
- Configure and verify the corresponding GTM/GA4 tags before using the new data-layer events in reports. Review any existing trigger named `contact_form_submit` when adopting the attempt event. A future confirmed-submission event must come from a readable, validated server acknowledgement or server-side tracking after acceptance.

The Google Sheet stores the subscriber list, but it does not send newsletters unless the Apps
Script also implements sending. Newsletter delivery, unsubscribe handling, and address deletion
must be handled by your Apps Script or manually. Keep the sheet private and restrict access because
it contains personal data.

## Edit the Navigation

The navigation links are in the `navigation` array in `src/data/site.ts`:

```ts
export const navigation = [
  { href: "/about/", label: "About" },
  { href: "/projects/", label: "Projects" },
  { href: "/research/", label: "Research" },
  { href: "/publications/", label: "Publications" },
  { href: "/blog/", label: "Blog" },
] as const;
```

Reorder these lines to change the menu order. Contact is rendered separately by `src/components/Header.astro`.

## Markdown Basics

````md
## Section heading

**Bold text**

*Italic text*

[Link text](https://example.com)

- List item
- Another item

```python
print("Code block")
```
````

## Publish Changes

Before publishing, run:

```bash
npm test
```

This builds the site and checks generated metadata, JSON-LD, internal links, sitemap coverage, H1 counts, and key CTA links.

Commit and push changes to `main`:

```bash
git add .
git commit -m "Update website content"
git push origin main
```

The workflow in `.github/workflows/deploy.yml` will:

1. Install dependencies.
2. Validate and build the Astro website.
3. Publish the generated files to `gh-pages`.
4. Deploy the site through GitHub Pages.

You can watch its progress in the repository's **Actions** tab.

## Common Problems

### Astro says Node 20 is unsupported

Install Node 22.12 or newer, or use the temporary `npm exec --package=node@22` commands from the Quick Start section.

### A content file fails validation

Run `npm run check`. Astro will report the file and incorrect field. Compare its frontmatter with the templates above and with `src/content.config.ts`.

### A page is missing

Check that:

- The file ends in `.md` or `.mdx`.
- The frontmatter begins and ends with `---`.
- `draft` is not `true` for a blog post.
- The category or publication type uses one of the exact valid values.

### A GitHub Pages deployment fails

Open **Actions**, select the failed workflow, and inspect the **Build** step. Most failures are invalid content metadata or a missing file referenced by a page.

## Safe Editing Routine

1. Create or edit one content file.
2. Run `npm run check`.
3. Start `npm run dev` and inspect the page.
4. Run `npm run build`.
5. Commit and push to `main`.

This keeps content changes small and makes errors easy to identify.

## Scheduled project and example content

The November 2026 sequence releases at 09:00 Europe/Zurich each day.

| Date | Destination |
| --- | --- |
| November 11 | `/work-with-me/` |
| November 12 | `/work-with-me/website-audit-automation/` |
| November 13 | `/examples/website-audit-report/` |
| November 14 | `/work-with-me/pdf-automation/` |
| November 15 | `/examples/pdf-extraction/` |
| November 16 | Updated `/projects/pdf-processing-platform/` |

New pages live in `src/content/funnel/`. Frontmatter supplies the route and an explicit
ISO publication timestamp with offset. `src/content/projectUpdates/` holds the delayed
PDF project replacement. The existing project stays available until that update is due.
The project helper applies the released title, description, status, tags, technologies,
and body to the existing canonical route and relevant project listings.

The publication predicate freezes one timestamp for each build. Routes, contextual links,
the footer link, the blog guide listing, and RSS use the same predicate. Future pages are
excluded from generated output and the generated sitemap. The source repository is public,
so scheduled Markdown is visible there before publication on the website.

The deploy workflow runs daily with `cron: "0 9 * * *"` and `timezone: "Europe/Zurich"`,
which adjusts the UTC build trigger when daylight saving changes. GitHub Actions schedules
are best effort. Queue time and build/deploy time can delay the live page after 09:00.
A push or manual deploy also includes any entries whose publication timestamp has passed.
If a scheduled run is dropped, the next successful build catches up on due content.
See [GitHub scheduling documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

Run `node scripts/check-scheduled-content.mjs` to build just before and at all six release
boundaries and check routes, output leaks, sitemap, RSS, guide listings, project replacement,
and internal links. This takes multiple builds. `CONTENT_BUILD_TIME` is a local verification
override. Do not set it in the deployment environment. Run `npm test` afterward to restore
output built for the current time.

Examples are synthetic and must stay labeled. The PDF case study reflects the public
browser editor source, rather than claiming extraction benchmarks or client outcomes.
New CTAs use the existing `cta_click` data-layer convention. GTM/GA4 delivery and confirmed
contact acceptance still need their separate configuration and verification.
