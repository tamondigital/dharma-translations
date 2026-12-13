"""One 1200×630 link-preview image per text, from content/index.json, into public/og/<slug>.png.

Fills the scripts/og-image.html card (Chinese title as kicker, English title, author and CBETA id) and
screenshots it with headless Chrome. Run after a snapshot that adds or renames a text:
  python3 scripts/og_texts.py            # every text without an image
  python3 scripts/og_texts.py --all      # every text
A text without an image keeps the site's og.png (src/lib/seo.ts textImage).
"""
import argparse
import html
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NEEDLES = ('<div class="kicker">Chinese Buddhist texts</div>', "<h1>Dharma<br>Translations</h1>",
           '<div class="sub">Provisional English, line by line</div>', "family=Noto+Serif:")

# The title is fitted in the page once the web fonts load: up to three lines beside the lotus at 64px or more,
# else up to three lines across the full text column without it, never under 44px; the block stays above the footer.
FIT = """<script>
document.fonts.ready.then(() => {
  const h = document.querySelector("h1"), lotus = document.querySelector(".lotus");
  const ok = (px, w) => { h.style.fontSize = px + "px"; h.style.maxWidth = w + "px";
    return h.scrollWidth <= w && h.getBoundingClientRect().height <= px * 1.1 * 3 + 2
      && document.querySelector(".wrap").getBoundingClientRect().bottom <= 486; };
  let px = 84;
  while (px > 64 && !ok(px, 600)) px -= 2;
  if (ok(px, 600)) return;
  lotus.style.display = "none";
  for (px = 84; px > 44 && !ok(px, 980); px -= 2);
});
</script>"""


def card(template, t):
    s = template.replace(NEEDLES[0], f'<div class="kicker" lang="zh-Hant">{html.escape(t["title_zh"])}</div>')
    s = s.replace(NEEDLES[1], f"<h1>{html.escape(t['title_en'])}</h1>")
    s = s.replace(NEEDLES[2], f'<div class="sub">{html.escape(t["author_en"])} · CBETA {html.escape(t["id"])}</div>')
    s = s.replace("family=Noto+Serif:", "family=Noto+Serif+TC:wght@600&family=Noto+Serif:")
    s = s.replace('font-family:"Noto Serif",', 'font-family:"Noto Serif","Noto Serif TC",')
    s = s.replace("<span>Chinese text: CBETA</span>", "<span>Provisional English, line by line</span>")
    s = s.replace("</style>", ".sub{max-width:980px}</style>")
    return s.replace("</body>", FIT + "</body>")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="redraw every text, not only those without an image")
    args = ap.parse_args()
    template = (ROOT / "scripts" / "og-image.html").read_text(encoding="utf-8")
    for needle in NEEDLES + ("<span>Chinese text: CBETA</span>",):
        if needle not in template:
            sys.exit(f"scripts/og-image.html no longer has {needle}; update scripts/og_texts.py")
    made = 0
    for t in json.loads((ROOT / "content" / "index.json").read_text(encoding="utf-8"))["texts"]:
        out = ROOT / "public" / "og" / f"{t['slug']}.png"
        if out.exists() and not args.all:
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".html", dir=ROOT / "scripts", delete=False, encoding="utf-8") as f:
            f.write(card(template, t))
        try:
            subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--window-size=1200,630", "--virtual-time-budget=8000", f"--screenshot={out}",
                            Path(f.name).as_uri()], check=True, capture_output=True)
        finally:
            Path(f.name).unlink()
        made += 1
        print(out.relative_to(ROOT))
    print(f"{made} image(s) written")


if __name__ == "__main__":
    main()
