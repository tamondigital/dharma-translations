// JSON-LD and link-preview pieces shared by the pages.
import { existsSync } from "node:fs";
import { site, url } from "./data";

// the one WebSite node is tiedy.com's, on the root page; this site is a section of it
export const ROOT_WEBSITE = { "@type": "WebSite", "@id": "https://tiedy.com/#website", name: "tiedy", url: "https://tiedy.com/" };

// author_en is display text: "translated by X (…)" names the translator, "attributed to X (…)" or "X (…)" the author;
// the bracketed dynasty and dates are dropped from the name
export function workPeople(authorEn: string): { author?: object; translator?: object } {
  const m = authorEn.match(/^(translated by |attributed to )?(.+?)(?:\s*\([^)]*\))?$/);
  const person = { "@type": "Person", name: (m?.[2] ?? authorEn).trim() };
  return m?.[1] === "translated by " ? { translator: person } : { author: person };
}

// a text's link-preview image (scripts/og_texts.py writes public/og/<slug>.png); the site's og.png without one
export type OgImage = { path: string; alt: string };
export const siteImage: OgImage = { path: url("og.png"), alt: `${site.title}: provisional English of Chinese Buddhist texts` };
export const textImage = (t: { slug: string; title_en: string; title_zh: string }): OgImage =>
  existsSync(`${process.cwd()}/public/og/${t.slug}.png`)
    ? { path: url(`og/${t.slug}.png`), alt: `${t.title_en} (${t.title_zh}): provisional English, line by line` }
    : siteImage;

// the site's publisher, one node for all of tiedy.com (defined on the root page)
export const PUBLISHER = { "@type": "Organization", "@id": "https://tiedy.com/#org", name: "tiedy", url: "https://tiedy.com/" };

export const breadcrumbs = (items: [string, string][]) => ({
  "@type": "BreadcrumbList",
  itemListElement: items.map(([name, item], i) => ({ "@type": "ListItem", position: i + 1, name, item })),
});
