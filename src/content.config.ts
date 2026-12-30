import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "zod";

const linkSchema = z.object({
  label: z.string(),
  href: z.string(),
});

const projects = defineCollection({
  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/content/projects" }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      description: z.string(),
      date: z.string().regex(/^\d{4}-\d{2}(?:-\d{2})?$/),
      status: z.string(),
      category: z.enum(["Product", "Data", "Automation", "Website"]),
      tags: z.array(z.string()),
      technologies: z.array(z.string()),
      featured: z.boolean().default(false),
      image: image().optional(),
      previewImage: z.string().optional(),
      previewImageAlt: z.string().optional(),
      previewUrl: z.url().optional(),
      links: z.array(linkSchema).default([]),
    }),
});

const publications = defineCollection({
  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/content/publications" }),
  schema: z.object({
    title: z.string(),
    abstract: z.string(),
    seoTitle: z.string().optional(),
    seoDescription: z.string().optional(),
    authors: z.array(z.string()),
    date: z.string().regex(/^\d{4}-\d{2}(?:-\d{2})?$/),
    venue: z.string(),
    type: z.enum(["Journal article", "Conference paper", "Workshop paper", "Thesis", "Report"]),
    keywords: z.array(z.string()),
    featured: z.boolean().default(false),
    doi: z.string().optional(),
    pdf: z.string().optional(),
    slides: z.string().optional(),
    bibtex: z.string(),
    citation: z.string(),
    project: z.string().optional(),
    links: z.array(linkSchema).default([]),
  }),
});

const blog = defineCollection({
  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/content/blog" }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      description: z.string(),
      publishedAt: z.coerce.date(),
      seoTitle: z.string().optional(),
      seoDescription: z.string().optional(),
      updatedAt: z.coerce.date().optional(),
      tags: z.array(z.string()),
      category: z.string(),
      image: image().optional(),
      imageAlt: z.string().optional(),
      // Files a reader gets after signing up for the newsletter, stored in public/downloads/.
      downloads: z.array(z.object({ file: z.string(), label: z.string() })).default([]),
      linkedin: z.string().optional(),
      draft: z.boolean().default(false),
    }),
});

const funnel = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/funnel" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    route: z.string().regex(/^\/(?:work-with-me|examples)(?:\/[a-z0-9-]+)*\/$/),
    publishedAt: z.coerce.date(),
    category: z.enum(["Working together", "Automation", "Document AI", "Example"]),
  }),
});

const projectUpdates = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/projectUpdates" }),
  schema: z.object({
    projectId: z.string(),
    title: z.string(),
    description: z.string(),
    status: z.string(),
    technologies: z.array(z.string()),
    tags: z.array(z.string()),
    publishedAt: z.coerce.date(),
  }),
});

// German and Hungarian versions, one file per language: de/<id>.md and hu/<id>.md.
// Dates, links, tags and images always come from the English file.
const projectTranslations = defineCollection({
  loader: glob({ pattern: "{de,hu}/*.md", base: "./src/content/projectTranslations" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    status: z.string(),
    previewImageAlt: z.string().optional(),
    // For a text that belongs to a dated project update: English until that moment.
    publishedAt: z.coerce.date().optional(),
  }),
});

const publicationTranslations = defineCollection({
  loader: glob({ pattern: "{de,hu}/*.md", base: "./src/content/publicationTranslations" }),
  schema: z.object({ abstract: z.string() }),
});

// An article is translated when de/<id>.md and hu/<id>.md both exist. Otherwise it stays English in all languages.
const blogTranslations = defineCollection({
  loader: glob({ pattern: "{de,hu}/*.md", base: "./src/content/blogTranslations" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    seoTitle: z.string().optional(),
    seoDescription: z.string().optional(),
    imageAlt: z.string().optional(),
    downloads: z.array(z.object({ file: z.string(), label: z.string() })).default([]),
  }),
});

export const collections = {
  projects, publications, blog, funnel, projectUpdates, projectTranslations, publicationTranslations,
  blogTranslations,
};
