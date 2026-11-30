import type { APIRoute } from "astro";
import { texts, type Text } from "../../lib/data";

// Every transcript line the line-by-line panels quote, once: { lesson: { lineNo: text } }.
// The page leaves these out and fills them in when a panel opens (see Words.astro `lazy`).
export function wordsOf(t: Text): Record<string, Record<string, string>> {
  const out: Record<string, Record<string, string>> = {};
  const add = (lesson: string, lines: { n: number; text: string }[]) => {
    const m = (out[lesson] ??= {});
    for (const l of lines) m[l.n] = l.text;
  };
  for (const s of t.sections) for (const g of s.segs) {
    for (const w of g.words) add(w.lesson, w.lines);
    for (const n of g.notes) if (n.href) add(n.lesson, n.words);
  }
  return out;
}

export function getStaticPaths() {
  return texts.map((t) => ({ params: { id: t.id }, props: { t } }));
}
export const GET: APIRoute = ({ props }) =>
  new Response(JSON.stringify(wordsOf(props.t as Text)), { headers: { "Content-Type": "application/json; charset=utf-8" } });
