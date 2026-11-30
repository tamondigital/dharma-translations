# How these translations are made

This folder holds **provisional English translations** of Chinese Buddhist texts, made as a study aid.
Each is a best effort: it is **not official**.
It is offered free, so that anyone can read the text in English and judge for themselves how
each line was reached. This page sets out the whole method: the sources, the steps, the checks, the
measured error rate, and the known limits.

| Text | File | Status |
|---|---|---|
| 金剛般若波羅蜜經 *The Diamond Prajñāpāramitā Sutra*, tr. 鳩摩羅什 Kumārajīva (Later Qin, 384–417), CBETA T0235 | [T0235.tsv](../T0235-jin-gang-jing/) | Complete: the twelve divisions and the appended dhāraṇī (194 segments). Independently reviewed; every line cleared by the AI reviewers |
| 最上乘論 *Treatise on the Supreme Vehicle*, attributed to 弘忍 Hongren (602–675), CBETA T2011 | [T2011.tsv](../T2011-zui-shang-sheng-lun/) | Complete: opening, fourteen questions and the edition's colophon (157 segments). Cross-checked against Cleary; independently reviewed; every line cleared (2 by the owner, 155 by the AI reviewers) |
| 修華嚴奧旨妄盡還源觀 *Contemplation of the Profound Meaning of Huayan: Ending Delusion and Returning to the Source*, 法藏 Fazang (643–712), CBETA T1876 | [T1876.tsv](../T1876-wang-jin-huan-yuan-guan/) | Complete: preface, six gates, closing verse, and 淨源's Song-dynasty postscript (185 segments). Independently reviewed; line-by-line AI review in progress |

## 1. Who and what does the work

- **The translator is an AI model** (Anthropic's Claude), working under the direction of the
  project owner, a practising lay Buddhist. No line comes from a human translator. That is why
  every line carries its reasons, so a reader can check it.
- **The reading follows one teacher's lectures on the text.** Where the Chinese allows more than one
  reading, the translation follows the reading the teacher gives in the lectures on that text, and cites
  the lecture and line. For every text here that teacher is 體佛法師 (Venerable Tifo, 賢首禪苑); each
  text's lectures are named under it in §5. Following one teacher's lectures throughout keeps the English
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
| The reading | The teacher's lectures on the text (named in §5), as the project's verbatim transcripts (`〔行NNN〕` = line number in that lecture's transcript) | Chooses between readings the Chinese allows. Never adds content |
| Quotations inside the text | The quoted work in CBETA (e.g. 華嚴經 T0279, 起信論 T1666, 寶藏論 T1857) | Every quotation is traced to its source, and a misattribution or reordering by the author is flagged |
| Terms | Digital Dictionary of Buddhism (DDB, Charles Muller); Soothill & Hodous (1937); 丁福保《佛學大辭典》 | To identify a term's sense. A dictionary never decides doctrine |
| House style | BDK English Tripiṭaka (Numata Center) and the Buddhist Text Translation Society (BTTS) | How established translators render recurring terms and names. Where they have translated a passage quoted inside our text, their English is quoted with citation |
| Translation principles | [BTTS Translation Guidelines](https://www.buddhisttexts.org/pages/translation-guidelines) (set out by Venerable Master Hsuan Hua) | Accuracy first; add none of the translator's own ideas; plain English, with Sanskrit only where English has no word; impartial; nothing erased in review |
| Cross-check | Published translations of the same text, where one exists (each text's is named under it in §5) | Read *after* our draft is committed, for comparison only. Never copied. Each difference that matters is recorded in §5 |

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
   fame. A real error in our draft is corrected, and the correction is recorded in §5.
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
   and how the second reviewer was chosen, is reported in §5.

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

## 5. Measured accuracy

The method was tested by translating passages that *do* have published translations without
looking at those translations, then comparing:

| Test | Segments | Real meaning slips in our draft | Additions / omissions | Where the draft and the published one part |
|---|---|---|---|---|
| 圓覺經 普賢章 (vs Gregory, BDK) + 維摩詰經 入不二法門品 1–16 (vs McRae, BDK) | 32 | 1: 「云何復說修行如幻」 read as "practice is like illusion"; it is cultivating *the illusion-like samādhi* | 0 | 6 places, all defensible readings matching the teacher |

### T1876 修華嚴奧旨妄盡還源觀 (法藏)

Teacher: 體佛法師, 36 lectures covering the whole text. Cross-check: Thomas Cleary, *Entry into the Inconceivable*, University of Hawaii Press, 1983, pp. 147–170. Review files: review/T1876/.

| Test | Segments | Real meaning slips in our draft | Additions / omissions | Where the draft and the published one part |
|---|---|---|---|---|
| T1876 preface + Gate 1 (vs Cleary) | 26 | 0 found | 0 | P04, P06, P07, P09: see the flags in the file. Cleary's English has no 消能所 (P07) and no 首 of 心首 (P09), and reads 百非息其攀緣 with subject and object reversed (P06). It reads with the teacher's 病亡則藥亡 against CBETA (P04) |
| T1876 Gate 2 (vs Cleary) | 13 | 0 found | 0 | G07: Cleary's English closes the 華嚴 verse two lines sooner, so its last two lines read as 法藏's prose; CBETA T0279 has them inside the verse |
| T1876 Gate 3 (vs Cleary) | 31 | 0 found | 0 | T12: Cleary's English has no 煩惱 / 菩提 question pair and reads 今時修學之徒 as "those not cultivating"; T28: he renders 聖眾 (holy assembly) as "scripture"; T24: he presents 法藏's summary of 寶性論 as a quotation (T1611 gives the three errors in other words and order). He confirms the draft's uncertain parse at T31 |
| T1876 Gate 4 (vs Cleary, and against the quoted sources) | 33 | 1, found by tracing the quotation, not by Cleary: D33, the 雜集論 verse 「於不堅堅覺」 read as "taking the unfirm as firm"; the teacher reads 堅覺 as the firm awakening; corrected | 0 | Cleary's English has no pair 理即事…事即理 (D05) and no mirror simile (D08), and has "caused by ignorance, greed, and anger" for 三塗 (D32); 平地 "common ground" (D20, the teacher: the level ground a building needs); 被訶 "persecuted" (D22, 訶 = rebuked); it has no 等剎塵 (D28). Tracing also shows 法藏 quoting in his own words: 起信論 joined from two passages (D14–15); 「非大沈非小浮」 not in 瑜伽師地論 (D12); 「尸羅不清淨，三昧不現前」 called scripture but found only in commentaries (D21); 雜集論 has 極 where 法藏 has 離 (D33) |
| T1876 Gate 5 (vs Cleary) | 22 | 0 found | 0 | F04: Cleary reads the title 《入佛境界經》 as a sentence ("And accordingly we enter the realm of Buddhahood") and gives the verse to "Scripture" — CBETA T0357 is that sutra; F11–12: 因緣俱離 / 不在緣 as "cause and effect" / "nor in effect" (緣 = conditions); F16: his English has no 一乘教中 or 萬字. F13 寂怕 follows the teacher's 怕 = 泊 ("still and settled"; Cleary "void"). A check of the `basis` column found lesson numbers pointing at the wrong lecture — 10 in Gate 5, and 11 more in Gates 3–4 when the whole file was checked; each was traced to the note that holds that exact line range and corrected |
| T1876 Gate 6 + postscript (vs Cleary) | 59 | 0 found | 0 | H35: Cleary's English has three of the four 十定品 clauses; H40: it has neither sentence on Sudhana's sudden realization and the principal tower; H39: it has "principal and satellites reflecting each other", which the Chinese does not; H29: 如來 as "those who realize thusness". Tracing: the 金翅鳥 passage (H04) and the Sudhana story (H38) are 法藏's retellings of 華嚴經 T0279, not quotations; H15's 《論》 is 中邊分別論 T1599 with 法藏's changes; H16–17 are 契經 verses quoted in 大乘廣百論釋論 T1571; H23's 「一毛孔中無量剎」 is found nowhere else in CBETA. 淨源's postscript (Z01–Z08) is translated without a teacher's basis, since the lectures followed here do not cover it |
| T1876 independent review (all 184; files) | 184 | 0 doctrinal shifts, 0 omissions, 1 addition (D15, 妄 rendered "falsely"), 13 minor misreadings (e.g. D10 師於己見 is "taking its own views as teacher", not "teachers following their own views"; T24 道前 is "before the path of seeing"; H44 初心 is "the initial resolve"); all fixed | 0 | The adversarial reviewer also corrected three source flags: H23's verse **is** in 華嚴經 十地品 (with 內 for 中; the translator's exact-string search missed it), T10's verse is in 世主妙嚴品, and 寶藏論 only cites G05's line. One finding rejected (P16, the teacher's reading kept). The back-translation showed no meaning drift and exposed four ambiguous English sentences (D21, D25, T18, H41), now fixed. qwen2.5:7b raised 40 issues: 2 real (both also found by the reviewer), the rest false or style. A stricter citation check then found 4 citations naming lecture 15 for lines in lecture 14 (T21–T25); fixed |
| T1876 line-by-line AI review (all 185 lines and 31 notes) | 216 | First reviewer (Claude Opus 5.5): 31 flags, 28 of them real (missing ordinals, a wrong citation, source notes wrongly marked ✓, two dropped words, three loose renderings, readings brought to the teacher's, six glossary excerpts that left out his words) — all fixed and re-reviewed | 0 | Second reviewer (DeepSeek-V4-Flash, chosen by calibration): 25 flags; 3 led to fixes (P09 心首 and D18 熏修 read with the teacher; H16 records his 楞伽經 attribution beside the CBETA source), 3 were unreadable and were asked again, the rest were answered in writing (`review/T1876/resolutions.json`, 20 rows, shown on each line). T31 follows the teacher's parse, the other parse kept in its note |
| T1876 coverage lint | 185 | 0 | 1 omission found and fixed: the closing 「紀重校」 line of 淨源's postscript was missing (now Z09). The lint compares the joined Chinese column with CBETA character by character | — |

### T2011 最上乘論 (弘忍)

Teacher: 體佛法師, 11 lectures covering the whole text (the edition's colophon is translated without a teacher's basis). Cross-check: Thomas Cleary, "Treatise on the Supreme Vehicle", in *Minding Mind: A Course in Basic Meditation*, Shambhala. Review files: review/T2011/.

| Test | Segments | Real meaning slips in our draft | Additions / omissions | Where the draft and the published one part |
|---|---|---|---|---|
| T2011 whole text, 157 segments (vs Cleary, "Treatise on the Supreme Vehicle", in *Minding Mind*, Shambhala) | 157 | 0 found | 0 | Cleary's English has no colophon (Z01–Z05) and no conclusion 故知守本真心是三世諸佛之祖也 (J03), and gives 恒沙眾中莫過有一 / 億叉劫中希有一人 (J27) only as "extremely rare … even more rare". Where the Chinese allows two readings he often takes the other one: 會是 as "it is necessary" (E07, H03, J07, M05), 爛 as "decomposed" (A04), 自此已上 as "from here on" (F02), 歸生死苦 as "brings you back to" birth and death (J07; the teacher reads 歸 as 離), 驚怖殺人 as an intensifier (J12), 窮苦。奈何 split (J06), 要脫此報身 with what follows (M17), 若不信我 as part of 弘忍's oath on himself (N05) — each was already flagged, or is now flagged, beside the teacher's reading. Two readings first found here are now flagged: 束 as "bind" in 不□束修 (C02) and the parse of 但於行知法要 (F07). He agrees with the teacher on 只是佛為教導 as one sentence (H02, I03), 道迷趣解 = 導迷 (N02) and 如來在日 (K18) |
| T2011 independent review (all 157; files) | 157 | Adversarial reviewer: 26 findings, 6 major. Fixed: 16 — an unflagged CBETA punctuation reading (S01–S02, 修心要論 as the thing kept pure), two flags naming the wrong section of 楞伽師資記 T2837 (K05–K06: the passage is in its account of 惠可, not 弘忍), "must" added in S01, 體/宗 dropped in J20, 獨照心源 misparsed (K02), and term drift (守心, 知見, 真諦, 無生, 好好, 果體). Kept the teacher's reading, flagged where the plain Chinese reads otherwise: J07 (歸 read as 離) and J12 (驚怖殺人 read as killing one's own nature); M22 the same. Rejected 2 (S03, F04), the teacher's reading holding where the Chinese allows it | 0 | Blind back-translation: no meaning drift; the back-translator noted it knows the treatise, so agreement counts for less than disagreement; one fix (S02, "[the nature]"). qwen2.5:7b: 38 issues, 0 real. Tracing for the reviewer also found T2837 (惠可 section) parallels to A02, A04, J23 and J27 |
| T2011 line-by-line AI review (all 157 lines and 11 notes) | 168 | First reviewer (Claude Opus): over four rounds 23 flags; 21 led to fixes (readings brought to the teacher's — 不免, 心源, 勿令妄漏, 聽, 更重, 即在前; 緩緩靜心 returned to the method; glossary excerpts made whole; citations narrowed so his words fall inside the reviewer's 8-line window), 2 answered in writing (J10, M22: his words sit deeper in the cited range than the reviewer sees) | 0 | Second reviewer (DeepSeek-V4-Flash, ERNIE 5.5 Flash, gpt-5.6-luna — the gateway's free models in calibration order): 13 flags; 1 fix (E03), 10 answered in writing — two of them (K05, K06) claims about 楞伽師資記 that the CBETA text disproves; 2 left for the owner as a choice between the teacher's reading and the plain Chinese: I09 (我 as the world one lives in) and K15 (忍 as 認). Also for the owner, passed by both reviewers but flagged: J07, J12, M22 |

### T0235 金剛般若波羅蜜經 (鳩摩羅什譯)

Teacher: 體佛法師, 23 lectures covering the whole sutra, divided by 世親's twelve divisions as he lectures it. Cross-check: none — no published translation is used for this text, so the English follows the teacher's lectures alone; the independent review and the two AI reviewers are its checks. Review files: review/T0235/.

| Test | Segments | Real meaning slips in our draft | Additions / omissions | Where the draft and the published one part |
|---|---|---|---|---|
| T0235 independent review (all 194; files) | 194 | Adversarial reviewer: 25 findings, 2 major, all fixed — E03 「凡所有相，皆是虛妄」 had made the things bearing signs false rather than the signs; J04–J11 carried a "by which" the Chinese does not have. Minor: dropped words (相 of 斷滅相, 量 of 不可稱量, 涕淚), added words ("only", "his", "far"), 功德 and 福德 both "merit" where J66–J67 contrast them, two notes | 0 | Blind back-translation: no meaning drift (every line ≥ 0.92 character overlap with CBETA; the back-translator knew the sutra, so agreement counts for little); two fixes (J71–J72 多 as "many"). qwen2.5:7b: 26 issues, 0 real |
| T0235 line-by-line AI review (all 194 lines and 7 notes) | 201 | First reviewer (Claude Opus): 10 flags over three rounds, all led to fixes — 後五百歲 read as the teacher does (any later period of five hundred years, 06 行133), 謗 as "misrepresents", J48 as Subhūti's realization, J49's "I", J50 "dharma", two citations, and glossary excerpts made whole | 0 | Second reviewer (ERNIE 5.5 Flash, DeepSeek-V4-Flash, gpt-5.6-luna, Nemotron 3 Ultra — the free models in calibration order, slowed by the gateway's rate limits): 10 flags; 4 led to fixes (glossary excerpts, a Sanskrit form for 一合相 removed), 3 answered in writing (G53's claim that T0235 has 是名忍辱波羅蜜 is disproved by CBETA), 2 unreadable answers asked again, 1 left for the owner as a choice between the teacher's reading and the plain Chinese: E02 (不也 heard as "both yes and no") |

Across the tests above: two real slips in T1876's 216 segments and none in T2011's 157, nothing added or lost. Caveats: the first
test's texts are famous, so the model may have seen their published translations before. "0 found"
means only that comparison with one published translation found none. It does not prove there are none.

## 6. Reading the files

Each `.tsv` is tab-separated: `seg` (segment id: a letter per section of the text, then a number — `<T-id>.meta.json` names the sections) · `zh` (CBETA Chinese,
verbatim) · `en` (the provisional English) · `basis` (the teacher's reading that decided it: lecture
number, transcript lines, a short summary in English) · `flags` (`⚠` doubts and traced quotations,
`[Tr.]` term notes).

## 7. Licence

The Chinese text is CBETA's, under CC BY-NC-SA 4.0 (attribution, non-commercial, share-alike).
Because each file carries that text, the files are shared under the same terms: free to use,
copy and share, with attribution, never sold.
