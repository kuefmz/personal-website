import { getCollection, type CollectionEntry } from "astro:content";
import { isBlogPublished } from "./blogPublication";
import type { Locale } from "../i18n";

export type Article = {
  post: CollectionEntry<"blog">;
  content: CollectionEntry<"blog"> | CollectionEntry<"blogTranslations">;
  /** False when the reader's language is missing and the English article is shown instead. */
  translated: boolean;
};

/** Published articles, newest first, with the title, description and files in the reader's language. */
export async function getArticles(locale: Locale = "en"): Promise<Article[]> {
  const posts = (await getCollection("blog", isBlogPublished))
    .sort((a, b) => b.data.publishedAt.valueOf() - a.data.publishedAt.valueOf());
  if (locale === "en") return posts.map((post) => ({ post, content: post, translated: true }));
  const translations = await getCollection("blogTranslations");
  return posts.map((post) => {
    const content = translations.find(({ id }) => id === `${locale}/${post.id}`);
    if (!content) return { post, content: post, translated: false };
    // The English search title must not end up on a translated page.
    const data = { ...post.data, seoTitle: undefined, seoDescription: undefined, ...content.data };
    return { post: { ...post, data }, content, translated: true };
  });
}
