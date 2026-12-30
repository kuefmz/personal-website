import { appendFileSync, existsSync, readdirSync } from "node:fs";
import de from "./de.json";
import hu from "./hu.json";

export type Locale = "en" | "de" | "hu";
export const locales: Locale[] = ["en", "de", "hu"];

// The English text is the key, so every sentence on a page exists in all three languages.
// A sentence without a translation stops the build. Run `I18N_MISSING=missing.txt npm run build`
// to collect everything that is missing in one file instead.
const dictionaries: Record<Exclude<Locale, "en">, Record<string, string>> = { de, hu };
const numberLocale = { en: "en", de: "de-CH", hu: "hu" } as const;

const translatedPages = ["about", "projects", "research", "publications", "contact", "talks", "cv", "experience", "skills"];

const articlesIn = (locale: string) => {
  const folder = `src/content/blogTranslations/${locale}`;
  return new Set(existsSync(folder) ? readdirSync(folder).filter((file) => file.endsWith(".md")).map((file) => file.slice(0, -3)) : []);
};
const translatedArticles = articlesIn("de");
const hungarianArticles = articlesIn("hu");
const halfTranslated = [...translatedArticles].filter((id) => !hungarianArticles.has(id))
  .concat([...hungarianArticles].filter((id) => !translatedArticles.has(id)));
if (halfTranslated.length) throw new Error(`Articles need both German and Hungarian: ${halfTranslated.join(", ")}`);

/** True for pages that exist at /, /de/ and /hu/. An article does when it has translations. */
export const isTranslated = (path: string) => {
  const clean = path.split(/[?#]/)[0];
  const [first, second] = clean.split("/").filter(Boolean);
  return clean === "/" || translatedPages.includes(first) || (first === "blog" && (!second || translatedArticles.has(second)));
};

// Names and years that read the same in every language.
const unchanged = new Set([
  "CI/CD", "Docker", "ELTE, Budapest", "Ericsson", "GCP", "MongoDB", "OCR", "Ontology Engineering Group, UPM", "Parquery",
  "PostgreSQL", "Python", "RAG", "RDF", "SHACL", "SPARQL", "SQL", "Sense6", "Springer Nature Link", "UBS", "UPM",
  "Universidad Politécnica de Madrid", "dbt",
]);

export const localeOf = (pathname: string): Locale => {
  const first = pathname.split("/")[1];
  return first === "de" || first === "hu" ? first : "en";
};

/** The same page without its language prefix. */
export const basePath = (pathname: string) => pathname.replace(/^\/(?:de|hu)(?=\/)/, "") || "/";

export const localize = (locale: Locale, href: string) =>
  locale !== "en" && href.startsWith("/") && isTranslated(href) ? `/${locale}${href}` : href;

/** Paths for src/pages/[...lang]/. */
export const languagePaths = () => locales.map((locale) => ({ params: { lang: locale === "en" ? undefined : locale } }));

export type Translate = (text: string, values?: Record<string, string | number>) => string;

export function useI18n(url: URL) {
  const locale = localeOf(url.pathname);
  const t: Translate = (text, values = {}) => {
    const key = text.replace(/\s+/g, " ").trim();
    let result = key;
    if (locale !== "en" && !unchanged.has(key) && !/^[\d–]+$/.test(key)) {
      result = dictionaries[locale][key];
      if (result === undefined) {
        const file = process.env.I18N_MISSING;
        if (!file) throw new Error(`No ${locale} translation in src/i18n/${locale}.json for: ${key}`);
        appendFileSync(file, `${locale}\t${key}\n`);
        result = key;
      }
    }
    return result.replace(/\{(\w+)\}/g, (match, name) => (name in values ? String(values[name]) : match));
  };
  return {
    locale,
    t,
    href: (path: string) => localize(locale, path),
    number: new Intl.NumberFormat(numberLocale[locale]),
    date: (value: Date, options: Intl.DateTimeFormatOptions = { day: "numeric", month: "long", year: "numeric" }) =>
      new Intl.DateTimeFormat(numberLocale[locale], { timeZone: "UTC", ...options }).format(value),
  };
}
