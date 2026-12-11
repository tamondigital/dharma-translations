# How these translations are made

This folder holds **provisional English translations** of Chinese Buddhist texts, made as a study aid.
Each is a best effort: it is **not official**.
It is offered free, so that anyone can read the text in English and judge for themselves how
each line was reached. This page sets out the method every text shares: the sources, the steps, the
checks and the known limits. What each check found in a text, and its measured error rate, is on that text's own page.

Each text has its own page, which names the teacher's lectures it follows, the published translation it was checked against, and what each check found:

- [金剛般若波羅蜜經 *The Diamond Prajñāpāramitā Sutra* (T0235)](../T0235-jin-gang-jing/method/)
- [最上乘論 *Treatise on the Supreme Vehicle* (T2011)](../T2011-zui-shang-sheng-lun/method/)
- [修華嚴奧旨妄盡還源觀 *Contemplation of the Profound Meaning of Huayan* (T1876)](../T1876-wang-jin-huan-yuan-guan/method/)

## 1. Who and what does the work

- **The translator is an AI model** (Anthropic's Claude), working under the direction of the
  project owner, a practising lay Buddhist. No line comes from a human translator. That is why
  every line carries its reasons, so a reader can check it.
- **The reading follows one teacher's lectures on the text.** Where the Chinese allows more than one
  reading, the translation follows the reading the teacher gives in the lectures on that text, and cites
  the lecture and line. For every text here that teacher is 體佛法師 (Venerable Tifo, 賢首禪苑); each
  text's lectures are named on its own page. Following one teacher's lectures throughout keeps the English
  consistent with the explanation shown beside each line.
- **Every line is checked before it is published.** In the BTTS method (below), a translation is
  certified by someone fluent in both languages and experienced in study and practice. One person
  cannot check every line of every text, so here the line-by-line check is made by a second AI
  reviewer, working from the Chinese and the teacher's own words, and the project owner decides
  every line it flags (step 8). The site says, line by line, which check a line has passed: the AI
  review, or the owner's own review. Nothing is published as certified by a person unless a person
  reviewed it.
- **Everything published is labelled AI-generated**, with a link to this page, so a reader always
  knows how the English was made. The same practice is used for the project's published study notes.

## 2. Sources

| Role | Source | How it is used |
|---|---|---|
| The text | CBETA (Chinese Buddhist Electronic Text Association), Taishō edition, e.g. T1876. Licence CC BY-NC-SA 4.0 | The Chinese of every segment, verbatim. CBETA's reading is followed even where a teacher recites a variant; the variant is flagged |
| The reading | The teacher's lectures on the text (named on the text's page), as the project's verbatim transcripts (`〔行NNN〕` = line number in that lecture's transcript) | Chooses between readings the Chinese allows. Never adds content |
| Quotations inside the text | The quoted work in CBETA (e.g. 華嚴經 T0279, 起信論 T1666, 寶藏論 T1857) | Every quotation is traced to its source, and a misattribution or reordering by the author is flagged |
| Terms | Digital Dictionary of Buddhism (DDB, Charles Muller); Soothill & Hodous (1937); 丁福保《佛學大辭典》 | To identify a term's sense. A dictionary never decides doctrine |
| House style | BDK English Tripiṭaka (Numata Center) and the Buddhist Text Translation Society (BTTS) | How established translators render recurring terms and names. Where they have translated a passage quoted inside our text, their English is quoted with citation |
| Translation principles | [BTTS Translation Guidelines](https://www.buddhisttexts.org/pages/translation-guidelines) (set out by Venerable Master Hsuan Hua) | Accuracy first; add none of the translator's own ideas; plain English, with Sanskrit only where English has no word; impartial; nothing erased in review |
| Cross-check | Published translations of the same text, where one exists (each text's is named on its own page) | Read *after* our draft is committed, for comparison only. Never copied. Each difference that matters is recorded on the text's page |

## 3. Principles

1. **Faithful before fluent.** Nothing is added and nothing is dropped. Awkward grammar may be
   smoothed. Ideas may not be added.
2. **The teacher chooses; he never adds.** A teacher's reading decides only between readings the
   Chinese itself allows, and the `basis` column cites where he gives it. His wider teaching on a
   passage belongs in the study notes, not in the translation.
3. **The Chinese is the authority.** Where a teacher recites a line differently from the canon,
   the translation follows the canon and the flag says what he said.
4. **Every doubt stays visible.** `⚠` marks an uncertain reading, a variant or a traced quotation.
   `[Tr.]` marks a note on a term: what the word is, never what the doctrine means.
5. **One term, one rendering,** unless the sense changes with context, and then the note says so.
   Indian names and terms take their Sanskrit form (tathāgatagarbha, samādhi). Chinese names take pinyin.
6. **Our own words.** The Buddha's teaching belongs to no one. A modern translator's English
   wording does, so published translations are read and learned from, cited, and never reproduced.

## 4. Steps for each section

1. **Fix the text.** Copy the CBETA Chinese verbatim and split it at clause or sentence boundaries, one
   segment per row.
2. **Gather the teacher's readings.** For each hard phrase, find where the teacher reads and
   explains it in his lectures, with line citations. These come from the project's study notes,
   which are themselves checked against the transcripts.
3. **Draft blind.** Translate from the Chinese, the teacher's readings and the dictionaries only.
4. **Commit before comparing.** The draft is committed to version control *before* any published
   translation of that section is opened. The commit is the proof that the draft was made
   independently.
5. **Check every citation and the coverage.** `scripts/provisional.py lint` matches each `basis` citation (lecture number + transcript lines) against the study note of that lecture, and checks that the Chinese column, joined, reproduces the CBETA text exactly — so no sentence is dropped. A finding is traced and corrected before going on.
6. **Cross-check.** Compare the draft with the published translation(s), segment by segment.
   Each difference is resolved by the Chinese and the teacher's reading, never by a translator's
   fame. A real error in our draft is corrected, and the correction is recorded on the text's page.
7. **Independent review** (results for each text in `review/<T-id>/`): a blind back-translation into Chinese by a model
   that never sees the original; a fresh AI reviewer told to assume errors, looking for additions,
   omissions and doctrinal shifts; and a small model from a different AI family. Every objection becomes a visible flag or a recorded fix.
8. **Line-by-line review.** A second AI reviewer (`scripts/provisional.py ai-review`, Claude Opus in a fresh
   context, which never sees the translator's reasoning) judges every line and every term note. It is given
   the Chinese, the English, the flags, and the teacher's evidence copied from the project's files: his own
   words from the lecture transcript where he gives the reading (法師原話) and the study notes on the passage
   (筆記整理). It passes a line only when nothing is added, omitted or misread, the English does not
   contradict the teacher's reading, and the flags are accurate; for a term note, only when the English
   excerpt faithfully translates the cited transcript lines. Anything else, or any doubt, is flagged with the
   Chinese words at issue. The project owner decides every flagged line in the project's local 譯經 tab, where
   each line shows the same evidence, and may review any passed line; the owner's mark outranks the AI's.
   Verdicts are kept in `review/<T-id>/ai-review.json` and the owner's marks in
   `review/<T-id>/certification.json`; each records a hash of what it judged, so a line changed afterwards
   is checked again. A text is published only when every line has passed one of the two checks.
   A **second reviewer** from a different model family then judges every line and note the same way, with the
   same evidence (`ai-review --second`: a free model reached through the owner's local gateways, chosen by a
   calibration on rows with known errors and rows known to be correct — `review/T1876/calibration/`; each verdict
   names the model that gave it). The first reviewer is the same family as the
   translator and can share its blind spots; the second cannot share them in the same way. A reviewer's flag
   counts only if it quotes the Chinese words at issue and those words are in the line; otherwise the line is
   asked again on its own. Once a text has a second review, a line is cleared by AI only when **both** reviewers
   pass it, or when each flag has been checked against the sources — the CBETA text and the teacher's transcript —
   and either fixed (the changed line is then reviewed again) or answered in writing. Every written answer is kept
   with the review files (`review/<T-id>/resolutions.json`) and shown on the line's page. Where the teacher's reading
   and the plain Chinese differ, the English follows the teacher: that is the method, not an exception, and it
   needs no further sign-off. Only a line whose English does not follow the teacher's reading goes to the owner. How often the two reviewers disagree,
   and how the second reviewer was chosen, is reported on each text's page.

### Term notes and the reading guide

A reader of the English alone also gets notes on key terms and a short guide before the text
(`<T-id>.glossary.tsv`). Each note keeps three sources apart, and labels each: **what the term is**
(identification only, from the dictionaries and established translators' usage, never doctrine); **where
the author explains it** in the text itself; and **how the teacher explains it**: his own words
from one passage of a lecture, translated, with the lecture and transcript lines cited so the Chinese can
be read beside it. Repetitions and asides such as 「聽得懂嗎」 ("do you follow?") are left out of the
translation; nothing is added, and nothing is summarised in the translator's words. Where the teacher
departs from the usual account, the note says so (⚠). `provisional.py lint` checks that each term occurs
in the English, that every segment id exists, and that every cited transcript line exists. Every note and
guide paragraph goes through the same line-by-line review (step 8); one that has not passed is not published.

### Other readings

Where the Chinese of a line genuinely allows a second reading, the page can show it beside the main English as
**another reading**: its English, why the Chinese allows it, and where it comes from. The main English follows the
teacher's reading; the other reading is labelled as one the Chinese also allows (or, where the main
English follows the plain Chinese, as the teacher's own reading), never as a correction. It is added only when it
accords with the Buddha's teaching as the teacher presents it, and it goes through the same review as every line.

## 5. Testing the method

The method was tested by translating passages that *do* have published translations without
looking at those translations, then comparing:

| Test | Segments | Real meaning slips in our draft | Additions / omissions | Where the draft and the published one part |
|---|---|---|---|---|
| 圓覺經 普賢章 (vs Gregory, BDK) + 維摩詰經 入不二法門品 1–16 (vs McRae, BDK) | 32 | 1: 「云何復說修行如幻」 read as "practice is like illusion"; it is cultivating *the illusion-like samādhi* | 0 | 6 places, all defensible readings matching the teacher |

The texts tested are famous, so the model may have seen their published translations before. Each text's
page reports what its own checks found.

## 6. Reading the files

Each `.tsv` is tab-separated: `seg` (segment id: a letter per section of the text, then a number — `<T-id>.meta.json` names the sections) · `zh` (CBETA Chinese,
verbatim) · `en` (the provisional English) · `basis` (the teacher's reading that decided it: lecture
number, transcript lines, a short summary in English) · `flags` (`⚠` doubts and traced quotations,
`[Tr.]` term notes).

## 7. Licence

The Chinese text is CBETA's, under CC BY-NC-SA 4.0 (attribution, non-commercial, share-alike).
Because each file carries that text, the files are shared under the same terms: free to use,
copy and share, with attribution, never sold.
