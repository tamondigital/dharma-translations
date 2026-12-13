# dharma-translations

Provisional English of Chinese Buddhist texts, published at **https://tiedy.com/dharma-translations/**.
`content/` is a generated snapshot published from upstream, where each text is translated and reviewed line by
line; this repo only renders it. A text appears only once every line has cleared review. The repo name is the URL
path: renaming the repo moves every URL.

## Build

```bash
npm install                 # once
npm run build               # → dist/, to check locally
npm run preview:dev         # local dev server; with a content-preview/ snapshot present it shows a "local preview" bar, noindex
gh workflow run deploy.yml  # a manual redeploy; every push to main deploys on its own
```

Publishing is the owner's decision, and every push to `main` deploys, so push only what the owner has decided to publish.
A text also needs an entry in `site.config.json` → `texts` (URL slug, English title, pinyin, author).

## Pages

- `/` texts · `/method/` how the translations are made
- `/<slug>/` one text in three views (`?view=read|bilingual|how`, remembered per browser): Read = the English alone with the reading guide and term notes (a marked term opens its note; the glossary closes the page); Side by side = Chinese beside English per line; a line the Chinese allows to be read another way carries an "another reading" mark that opens it; How it was made = side by side plus *Why this reading*: the teacher's reading,
  each `NN 行a–b` linked to that line of the lecture transcript on dharma-notes, and the flags
- `/files/<T-id>.tsv` the source file, CC BY-NC-SA 4.0

Links to dharma-notes are by URL only (`dharma_notes` in `site.config.json`); no code is shared between the sites.

## Look and layout

The site follows the shared **tiedy theme** (`../tamondigital.github.io/theme/`, see its README): the same header,
phone menu and system light/dark as 講經筆記. On a wide screen a text page has the 目次 rail on the left;
on a phone the same list opens from the 目次 button in the toolbar above the text, and a term's note opens as a
bottom sheet. After the theme changes: `npm run theme`, then rebuild.

## Link-preview images

A text's page and its method page use `public/og/<slug>.png`; every other page, and a text without one, uses `public/og.png`. `python3 scripts/og_texts.py` draws the missing text cards from `scripts/og-image.html` with headless Chrome (`--all` redraws every one); run it after a snapshot that adds or renames a text and commit `public/og/` with the snapshot.
