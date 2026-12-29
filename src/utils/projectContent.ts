import { getCollection } from "astro:content";
import { contentDateSortValue } from "./contentDate";
import { isScheduledPublished } from "./scheduledPublication";

import type { Locale } from "../i18n";

// Orgelia and Websiteli always come first, then featured projects, then the newest.
const pinned = ["orgelia", "websiteli"];
const pin = (id: string) => (pinned.includes(id) ? pinned.indexOf(id) : pinned.length);
type Project = Awaited<ReturnType<typeof getProjects>>[number]["project"];
export const byImportance = (a: Project, b: Project) =>
  pin(a.id) - pin(b.id)
  || Number(b.data.featured) - Number(a.data.featured)
  || contentDateSortValue(b.data.date) - contentDateSortValue(a.data.date)
  || a.data.title.localeCompare(b.data.title);

export async function getProjects(locale: Locale = "en") {
  const projects = await getEnglishProjects();
  if (locale === "en") return projects;
  const translations = await getCollection("projectTranslations");
  return projects.map(({ project }) => {
    const translation = translations.find(({ id }) => id === `${locale}/${project.id}`);
    if (!translation && process.env.I18N_MISSING) return { project, content: project };
    if (!translation) throw new Error(`No ${locale} translation: src/content/projectTranslations/${locale}/${project.id}.md`);
    const { publishedAt } = translation.data;
    if (publishedAt && !isScheduledPublished({ data: { publishedAt } })) return { project, content: project };
    return { project: { ...project, data: { ...project.data, ...translation.data } }, content: translation };
  });
}

async function getEnglishProjects() {
  const projects = await getCollection("projects");
  const updates = await getCollection("projectUpdates", isScheduledPublished);
  return projects.map((project) => {
    const update = updates
      .filter(({ data }) => data.projectId === project.id)
      .sort((a, b) => b.data.publishedAt.valueOf() - a.data.publishedAt.valueOf())[0];
    if (!update) return { project, content: project };
    return {
      project: {
        ...project,
        data: {
          ...project.data,
          title: update.data.title,
          description: update.data.description,
          status: update.data.status,
          technologies: update.data.technologies,
          tags: update.data.tags,
        },
      },
      content: update,
    };
  });
}
