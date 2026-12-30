import { readdirSync, readFileSync } from "node:fs";
import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";

// Articles carry real dates, so the sitemap can say when each one last changed.
const blogDir = new URL("./src/content/blog/", import.meta.url);
const articleDates = new Map(
  readdirSync(blogDir)
    .filter((file) => /\.mdx?$/.test(file))
    .flatMap((file) => {
      const text = readFileSync(new URL(file, blogDir), "utf8");
      const date = (text.match(/^updatedAt:\s*["']?(\S+?)["']?\s*$/m) ?? text.match(/^publishedAt:\s*["']?(\S+?)["']?\s*$/m))?.[1];
      return date ? ["", "/de", "/hu"].map((language) => [`https://jeniferciuciukiss.com${language}/blog/${file.replace(/\.mdx?$/, "")}/`, new Date(date).toISOString()]) : [];
    }),
);

export default defineConfig({
  site: "https://jeniferciuciukiss.com",
  integrations: [
    mdx(),
    sitemap({
      filter: (page) => !page.endsWith("/thanks/") && !page.endsWith("/404/"),
      serialize: (item) => {
        const lastmod = articleDates.get(item.url);
        return lastmod ? { ...item, lastmod } : item;
      },
    }),
  ],
  markdown: {
    shikiConfig: {
      theme: "github-dark-default",
      wrap: true,
    },
  },
  build: {
    format: "directory",
  },
});
