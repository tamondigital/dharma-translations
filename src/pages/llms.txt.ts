// /llms.txt (llmstxt.org): a plain map of the site for AI tools. Generated from the snapshot, like the pages.
import { site, texts, url } from "../lib/data";

export function GET({ site: origin }: { site: URL }) {
  const abs = (p: string) => new URL(url(p), origin).href;
  const out = [
    `# ${site.title}`,
    "",
    `> ${site.tagline}`,
    "",
    "Every English line is AI-generated under human direction and provisional. Each text follows a teacher's lectures on it; under each line the site shows the Chinese, the reading it follows and the teacher's own words. Quote the Chinese from CBETA and cite the page.",
    "",
    "## Texts",
    "",
    ...texts.map((t) => `- [${t.title_en}](${abs(`${t.slug}/`)}) (${t.title_zh}, ${t.author_en}, CBETA ${t.id}): ${t.n_segs} lines, read with the lectures of ${t.teacher_en}. [How it was translated](${abs(`${t.slug}/method/`)}) · [line-by-line spreadsheet](${abs(`files/${t.id}.tsv`)})`),
    "",
    "## About",
    "",
    `- [How these translations are made](${abs("method/")}): sources, steps, checks and limits`,
    `- [Study notes and transcripts](${site.notes}/) (Chinese): the lectures these translations follow`,
    "",
  ];
  return new Response(out.join("\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
