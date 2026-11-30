# CLAUDE.md

A static site (Astro) that renders provisional English translations of Chinese Buddhist texts. Human overview: README.md.

## Model routing

No job in this repo calls a model; the build is deterministic. Do not add a model call or an agent here without a human decision: the translations are reviewed upstream and must stay as published.

## Rules

- `content/` is a generated snapshot published from upstream; never hand-edit it, and never commit `content-preview/`. Translation fixes happen upstream.
- Committing a new snapshot to `content/` and deploying is a publish decision: the owner's, not the agent's.
- Every page keeps the AI-generated label and the link to the method page.
- Public voice: page text names the teacher each text follows and never ranks teachers, praises or grades anyone, or describes how material is selected.
- Links to dharma-notes are URLs only; never import code or data from that repo.
- The look and page chrome (tokens, header and phone menu, text size, light/dark, 目次 rail, cards) come from the shared tiedy theme in `../tamondigital.github.io/theme/` (its README is the contract). `src/styles/theme/` and `public/theme/` are synced copies: change the theme there, then `npm run theme`; never edit the copies. App styles in `src/styles/site.css` use the tokens only.
- The page names the AI reviewers by model only; never name the gateway that served a model.

## Quoted transcript lines load on demand

The line-by-line panels do not carry the teacher's quoted transcript lines in the page. `src/pages/words/[id].json.ts` writes each quoted line once per text (`{lesson: {lineNo: text}}`); a `lazy` `Words` renders a stub (`data-l`, `data-n`, source link) and the script in `[slug].astro` fills it when its `<details>` opens. Glossary and guide quotes stay inline (the term popover copies their HTML).
