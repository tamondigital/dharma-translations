#!/usr/bin/env python3
"""Snapshot mani's provisional canon translations into this site.

Reads (never writes) <mani>/reference/translation/provisional/:
  <T-id>.tsv                         seg · zh · en · basis · flags
  <T-id>.meta.json                   lectures + sections
  <T-id>.glossary.tsv                the reader's guide and term notes (id · kind · zh · term · sense · defined ·
                                     teacher · cite · flags); a row is certified under its id, h = sha1 of
                                     term..flags joined by tabs
  review/<T-id>/certification.json   {seg: {status, note, h, at}}, h = sha1(en)[:10]
  METHOD.md

  review/<T-id>/ai-review.json       {id: {verdict: pass|flag, reason, h, model, at}}, the AI reviewer's
  review/<T-id>/ai-review-2.json     the same from the second reviewer (a different model family)
  review/<T-id>/resolutions.json     written resolutions of reviewers' flags, decided against the sources

A line or glossary row is cleared for the site by mani's shared rule (provisional_evidence.row_state): the owner
certified it, or the AI reviewers passed it (both, once a text has a second review) or a flag was resolved in
writing against the sources; every mark must hold the hash of the current text (a changed line is not cleared).
Refuses (writes nothing) when mani's provisional_evidence.PRIVATE_VOICE matches the exported text.
Writes content/ (committed, deployed): a text only when every line is cleared, and only its cleared glossary rows.
Each exported row carries `review`: "owner" | "ai" | "draft" (draft only under --preview).
The teacher's evidence per line (his transcript lines and study-note rows) comes from mani's
pipelines/knowledgebase/src/provisional_evidence.py, imported read-only.
--preview writes every text to content-preview/ (gitignored) for `npm run preview:dev`; it never touches content/.
A text needs an entry in site.config.json `texts` (slug, English title) to be exported at all.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))
MANI = (ROOT / CFG["mani"]).resolve()
PROV = MANI / "reference" / "translation" / "provisional"
sys.path.insert(0, str(MANI / "pipelines" / "knowledgebase"))
from src import provisional_evidence as pe  # noqa: E402
CITE = re.compile(r"(?<![\d–-])(\d{2}) 行(\d+(?:[–-]\d+)?(?:, \d+(?:[–-]\d+)?)*)")
LESSON_NO = re.compile(r"(\d{2})\D*學習筆記\.md$")
TID = re.compile(r"^T\d{4}[A-Za-z]?$")
GLOSSARY_COLS = ["id", "kind", "zh", "term", "sense", "defined", "teacher", "cite", "flags"]


def model_name(model: str) -> str:
    """The reviewing model as a reader should see it: 'claude-opus-5-5' → 'Claude Opus 5.5'; a gateway's model id
    without its provider path or tier suffix. Gateways are never named on the site."""
    m = (model or "").split("/")[-1].split(":")[0]
    if m.lower().startswith("claude-"):
        w = m.split("-")[1:]
        ver = ".".join(x for x in w if x.isdigit())
        return " ".join(["Claude"] + [x.capitalize() for x in w if not x.isdigit()] + ([ver] if ver else []))
    return m


def reviewers_of(rid: str, ah: str, ai: dict, ai2: dict) -> list[str]:
    """The models whose verdict on the row as it stands now is on file, first reviewer first."""
    return [model_name(b[rid]["model"]) for b in (ai, ai2) if b.get(rid, {}).get("h") == ah and b[rid].get("model")]


def review_of(rid: str, h: str, ah: str, certs: dict, ai: dict, ai2: dict, res: dict) -> str:
    """"owner" | "ai" | "ai-resolved" | "draft", from mani's shared rule (provisional_evidence.row_state)."""
    st = pe.row_state(rid, h, ah, certs, ai, ai2, res)
    return {"certified": "owner", "ai-pass": "ai", "ai-resolved": "ai-resolved"}.get(st, "draft")


def read_tsv(p: Path) -> tuple[list[str], list[dict]]:
    head, segs = [], []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            head.append(line.lstrip("# "))
            continue
        c = line.split("\t")
        if len(c) < 3 or c[0] == "seg":
            continue
        c += [""] * (5 - len(c))
        segs.append({"id": c[0], "zh": c[1], "en": c[2], "basis": c[3], "flags": c[4]})
    return head, segs


def noted_lessons(lecture: dict) -> set[str]:
    d = MANI / "notes" / lecture["channel"] / lecture["playlist"]
    return {m.group(1) for f in d.glob("*學習筆記.md") if (m := LESSON_NO.search(f.name))} if d.is_dir() else set()


def basis_parts(basis: str, lecture: dict | None, noted: set[str]) -> list[dict]:
    """A basis or flags text as [{t}, {t, href}]: each `NN 行a–b` becomes 'lecture NN, lines a–b' with every range
    linked to that line of the lecture's transcript on dharma-notes, when the lecture has a note."""
    out, i = [], 0
    for m in CITE.finditer(basis):
        if m.start() > i:
            out.append({"t": basis[i:m.start()]})
        no = m.group(1)
        out.append({"t": f"lecture {no}, lines "})
        for k, rng in enumerate(m.group(2).split(", ")):
            if k:
                out.append({"t": ", "})
            first = re.split(r"[–-]", rng)[0]
            if lecture and no in noted:
                href = f"{CFG['dharma_notes']}/{lecture['channel']}/{lecture['playlist']}/{no}/transcript/#L{first}"
                out.append({"t": rng.replace("-", "–"), "href": href})
            else:
                out.append({"t": rng})
        i = m.end()
    if i < len(basis):
        out.append({"t": basis[i:]})
    return out


def attach_terms(segs: list[dict], terms: list[dict]) -> None:
    """Each segment gets en_parts [{t}, {t, term: id}]: a term's phrase is marked at its first occurrence in reading
    order (a phrase already inside another term's mark is not marked again); the term records that segment."""
    marks = {}
    for g in terms:
        for s in segs:
            i = s["en"].find(g["term"])
            taken = marks.get(s["id"], [])
            if i >= 0 and all(i + len(g["term"]) <= a or i >= b for a, b, _ in taken):
                marks.setdefault(s["id"], []).append((i, i + len(g["term"]), g["id"]))
                g["first_seg"] = s["id"]
                break
    for s in segs:
        parts, pos = [], 0
        for a, b, gid in sorted(marks.get(s["id"], [])):
            if a > pos:
                parts.append({"t": s["en"][pos:a]})
            parts.append({"t": s["en"][a:b], "term": gid})
            pos = b
        if pos < len(s["en"]):
            parts.append({"t": s["en"][pos:]})
        s["en_parts"] = parts


def method_md(published: dict[str, str]) -> str:
    """METHOD.md with its repo-relative links resolved: a published text's .tsv → its page; anything else
    inside mani (private) → plain text."""
    md = (PROV / "METHOD.md").read_text(encoding="utf-8")

    def link(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if re.match(r"https?://", target):
            return m.group(0)
        tid = Path(target).stem
        if target.endswith(".tsv") and tid in published:
            return f"[{label}](../{published[tid]}/)"
        return label

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, md)


def _without_words(j):
    if isinstance(j, dict):
        return {k: _without_words(v) for k, v in j.items() if k != "words"}
    return [_without_words(v) for v in j] if isinstance(j, list) else j


def private_voice(out: Path) -> list[str]:
    """Every hit of mani's PRIVATE_VOICE (who is approved, owner rulings, verdicts on a person, local paths) in the
    exported files, outside the teacher's own transcript lines, which are quoted as spoken."""
    hits = []
    for f in sorted(out.rglob("*")):
        if f.suffix not in (".json", ".md"):
            continue
        data = f.read_text(encoding="utf-8")
        if f.suffix == ".json":
            data = json.dumps(_without_words(json.loads(data)), ensure_ascii=False)
        hits += [f"{f.relative_to(out)}: …{data[max(0, m.start() - 40):m.end() + 40]}…"
                 for m in pe.PRIVATE_VOICE.finditer(data)]
    return hits


def export(preview: bool) -> int:
    final = ROOT / ("content-preview" if preview else "content")
    out = final.with_name(final.name + ".new")
    if out.exists():
        shutil.rmtree(out)
    (out / "texts").mkdir(parents=True)
    index, published = [], {}
    for tsv in sorted(p for p in PROV.glob("T*.tsv") if TID.match(p.stem)):
        tid = tsv.stem
        site = CFG["texts"].get(tid)
        if not site:
            print(f"{tid}: no entry in site.config.json texts — skipped")
            continue
        head, segs = read_tsv(tsv)
        meta = json.loads((PROV / f"{tid}.meta.json").read_text(encoding="utf-8"))
        rev = PROV / "review" / tid
        load = lambda f: json.loads((rev / f).read_text(encoding="utf-8")) if (rev / f).is_file() else {}
        certs, ai, ai2 = load("certification.json"), load("ai-review.json"), load("ai-review-2.json")
        res = load("resolutions.json")
        for s in segs:
            ah = pe.line_hash(s["en"], s["basis"], s["flags"])
            s["review"] = review_of(s["id"], pe.en_hash(s["en"]), ah, certs, ai, ai2, res)
            s["reviewers"] = reviewers_of(s["id"], ah, ai, ai2) if s["review"] != "draft" or preview else []
            r = res.get(s["id"])
            s["resolution"] = r["note"] if s["review"] == "ai-resolved" and r else None
        n_cert = sum(s["review"] != "draft" for s in segs)
        n_owner = sum(s["review"] == "owner" for s in segs)
        complete = n_cert == len(segs) and segs
        print(f"{tid}: {n_cert}/{len(segs)} lines cleared ({n_owner} by the owner, {n_cert - n_owner} by the AI reviewer)"
              + ("" if complete else " — not published"))
        if not complete and not preview:
            continue
        lecture = (meta.get("lectures") or [None])[0]
        noted = noted_lessons(lecture) if lecture else set()
        ev = pe.segment_evidence(segs, lecture, MANI / "notes") if lecture else {}
        tx = lambda les, a: f"{CFG['dharma_notes']}/{lecture['channel']}/{lecture['playlist']}/{les}/transcript/#L{a}"
        for s in segs:
            e = ev.get(s["id"], {"basis": [], "notes": []})
            s["words"] = [dict(w, href=tx(w["lesson"], w["a"])) for w in e["basis"] if w["lines"]]
            s["notes"] = [dict(n, href=tx(n["lesson"], n["a"]) if n["a"] else None) for n in e["notes"]]
            s["basis_parts"] = basis_parts(s["basis"], lecture, noted)
            s["flags_parts"] = basis_parts(s["flags"], lecture, noted)
        rows = pe.read_glossary(PROV / f"{tid}.glossary.tsv")
        for g in rows:
            g["review"] = review_of(g["id"], g["h"], g["h"], certs, ai, ai2, res)
            g["reviewers"] = reviewers_of(g["id"], g["h"], ai, ai2)
            g["resolution"] = res[g["id"]]["note"] if g["review"] == "ai-resolved" else None
            g["words"] = [dict(w, href=tx(w["lesson"], w["a"])) for w in pe.cited_words(lecture, g["cite"]) if w["lines"]] \
                if lecture else []
            g["teacher"] = [x.strip() for x in g["teacher"].split("¶") if x.strip()]
            g["cite_parts"] = basis_parts(g["cite"], lecture, noted)
            g["flags_parts"] = basis_parts(g["flags"], lecture, noted)
            g["defined_first"] = (re.findall(r"[A-Z]\d{2}", g["defined"]) or [None])[0]
        rows = [g for g in rows if g["review"] != "draft" or preview]
        print(f"{tid}: {sum(g['review'] != 'draft' for g in rows)} cleared glossary/guide row(s) exported"
              + (f", {sum(g['review'] == 'draft' for g in rows)} draft (preview)" if preview else ""))
        terms = [g for g in rows if g["kind"] == "term"]
        alts = {}
        for g in rows:
            if g["kind"] == "reading":
                alts.setdefault(g["defined"], []).append({
                    "id": g["id"], "label": g["term"], "en": g["sense"], "note_parts": g["flags_parts"],
                    "review": g["review"], "reviewers": g["reviewers"], "resolution": g["resolution"]})
        for s_ in segs:
            s_["alts"] = alts.get(s_["id"], [])
        attach_terms(segs, terms)
        sections, by_start, cur = [], {x["start"]: x for x in meta.get("sections", [])}, None
        for s in segs:
            if s["id"] in by_start or cur is None:
                cur = dict(by_start.get(s["id"], {"en": "Text", "zh": ""}), segs=[])
                sections.append(cur)
            cur["segs"].append(s)
        title_zh = re.sub(r"^T\d+\w? | \(.*\)$", "", head[0].split(" — ")[0]) if head else tid
        dates = [c["at"] for c in list(certs.values()) + list(ai.values()) if c.get("at")]
        text = {
            "id": tid, **site, "title_zh": title_zh, "lectures": meta.get("lectures", []),
            "certified": bool(complete), "certified_at": max(dates)[:10] if complete and dates else None,
            "n_segs": len(segs), "n_certified": n_cert, "n_owner": n_owner, "sections": sections,
            "reviewers": list(dict.fromkeys(r for s in segs for r in s["reviewers"])),
            "guide": [g for g in rows if g["kind"] == "guide"], "glossary": terms,
            "tsv": tsv.read_text(encoding="utf-8"),
        }
        (out / "texts" / f"{tid}.json").write_text(json.dumps(text, ensure_ascii=False, indent=1), encoding="utf-8")
        published[tid] = site["slug"]
        index.append({k: text[k] for k in ("id", "slug", "title_en", "title_zh", "title_pinyin", "author_en",
                                            "teacher_en", "certified", "certified_at", "n_segs", "n_certified", "n_owner")})
    (out / "index.json").write_text(json.dumps({"preview": preview, "texts": index}, ensure_ascii=False, indent=1),
                                    encoding="utf-8")
    (out / "method.md").write_text(method_md(published), encoding="utf-8")
    hits = private_voice(out)
    if hits:
        shutil.rmtree(out)
        print("refused: internal wording would be published (fix it in mani):", *hits, sep="\n  ")
        return 1
    if final.exists():
        shutil.rmtree(final)
    out.rename(final)
    print(f"wrote {final.relative_to(ROOT)}/: {len(index)} text(s)")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--preview", action="store_true", help="every text, certified or not, to content-preview/")
    if not PROV.is_dir():
        sys.exit(f"no mani checkout at {MANI}")
    sys.exit(export(ap.parse_args().preview))
