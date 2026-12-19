import { defineConfig } from "astro/config";
import { readFileSync } from "node:fs";
import sitemap from "@astrojs/sitemap";

const SITE = "https://tiedy.com", BASE = "/dharma-translations";

// <lastmod>: a text and its method page take the text's certified_at; the index pages the newest of them
function lastmods() {
  const { texts } = JSON.parse(readFileSync(new URL("./content/index.json", import.meta.url), "utf-8"));
  const m = new Map();
  let newest = null;
  for (const t of texts) {
    const d = t.certified_at;
    if (!d) continue;
    m.set(`${SITE}${BASE}/${t.slug}/`, d).set(`${SITE}${BASE}/${t.slug}/method/`, d);
    if (!newest || d > newest) newest = d;
  }
  if (newest) m.set(`${SITE}${BASE}/`, newest).set(`${SITE}${BASE}/method/`, newest);
  return m;
}
const dated = lastmods();

// every former slug of a text (site.config.json `former_slugs`) → a redirect page to its current URL
function formerSlugs() {
  const { texts } = JSON.parse(readFileSync(new URL("./site.config.json", import.meta.url), "utf-8"));
  const r = {};
  for (const t of Object.values(texts))
    for (const old of t.former_slugs ?? []) {
      r[`/${old}/`] = `${BASE}/${t.slug}/`;
      r[`/${old}/method/`] = `${BASE}/${t.slug}/method/`;
    }
  return r;
}

// GitHub Pages project site at https://tiedy.com/dharma-translations/ (custom domain on the tamondigital.github.io root repo).
// The repo name is the path: renaming the repo moves every URL.
export default defineConfig({
  site: SITE,
  base: BASE,
  trailingSlash: "always",
  build: { format: "directory" },
  redirects: formerSlugs(),
  integrations: [sitemap({
    serialize(item) {
      const d = dated.get(item.url);
      return d ? { ...item, lastmod: d } : item;
    },
  })],
});
