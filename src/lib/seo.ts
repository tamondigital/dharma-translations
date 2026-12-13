// JSON-LD pieces shared by the pages.

// the one WebSite node is tiedy.com's, on the root page; this site is a section of it
export const ROOT_WEBSITE = { "@type": "WebSite", "@id": "https://tiedy.com/#website", name: "tiedy", url: "https://tiedy.com/" };

// author_en is display text: "translated by X (…)" names the translator, "attributed to X (…)" or "X (…)" the author;
// the bracketed dynasty and dates are dropped from the name
export function workPeople(authorEn: string): { author?: object; translator?: object } {
  const m = authorEn.match(/^(translated by |attributed to )?(.+?)(?:\s*\([^)]*\))?$/);
  const person = { "@type": "Person", name: (m?.[2] ?? authorEn).trim() };
  return m?.[1] === "translated by " ? { translator: person } : { author: person };
}
