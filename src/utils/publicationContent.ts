import { getCollection } from "astro:content";
import type { Locale } from "../i18n";

/** Papers keep their original title. The abstract and the page text are translated. */
export async function getPublications(locale: Locale = "en") {
  const publications = await getCollection("publications");
  if (locale === "en") return publications;
  const translations = await getCollection("publicationTranslations");
  return publications.map((publication) => {
    const translation = translations.find(({ id }) => id === `${locale}/${publication.id}`);
    if (!translation && process.env.I18N_MISSING) return publication;
    if (!translation) throw new Error(`No ${locale} translation: src/content/publicationTranslations/${locale}/${publication.id}.md`);
    return {
      ...publication,
      data: { ...publication.data, seoDescription: undefined, ...translation.data },
      translation,
    };
  });
}
