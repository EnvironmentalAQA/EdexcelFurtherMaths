# Edexcel A level Further Mathematics (9FM0) revision site

Built the same way as the Edexcel Maths site: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py              # every 9FM0 paper (Core Pure 1 and 2, all eight options), mark schemes, reports, spec, formulae booklet
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `edxfm-site` launch configuration (port 8799). Maths is typeset by KaTeX from a CDN, so the site needs an internet connection.

## What is where

- `bank/topics.py` – 36 topics: 12 Core Pure topics (Papers 1 and 2) and three for each option (3A FP1, 3B FS1, 3C FM1, 3D D1, 4A FP2,
  4B FS2, 4C FM2, 4D D2), with keyword rules for sorting real questions.
- `bank/q_*.py` – practice questions with Edexcel mark schemes: each line starts with its code (`M1:`, `A1:`, `B1:`, `dM1:`, `A1ft:`, `A1*:`)
  and the codes must add up to the part's marks. Maths goes in `$...$`; matrices and column vectors use `\begin{pmatrix}...\end{pmatrix}`
  (also `bmatrix`, `vmatrix`) – KaTeX draws them on the site and `gen/mathtex.py` composes them cell by cell for the PDFs.
- `bank/notes_*.py` – notes, key results, worked examples, common mistakes, quick checks (`MCQS`, written with the right answer first;
  `build.py` spreads the key over A–D) and the Formulae page (`FORMULAE`).
- `tools/past.py` – Edexcel splitter (bold "3." labels, "(a)" parts, bold "(4)" marks, checked against the 75-mark totals).
- `gen/pastidx.py` – topic per part (Core Pure topics for /01 and /02, the option's own topics for 3A–4D) and a 1–5 difficulty.
  A few Pearson PDFs use fonts whose text extracts as shifted codes (`*LYHQ` = "Given"); `unshift()` repairs it.
  Hand fixes go in `bank/past_overrides.py`.
- `gen/mocks.py` – mocks: Papers 1 and 2 exactly 75 marks across at least seven Core Pure topics; option papers exactly 75 marks on one option.
- `gen/builder_js.py` – the Build-a-paper page and its in-browser PDF export.

Real Pearson papers, mark schemes and reports are © Pearson Education Ltd and linked for private revision; everything else is original.

## Old-specification papers

Questions from the Edexcel GCE Further Mathematics (FP1-FP3, M1-M3, S2-S3, D1-D2) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied.

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out)
and keyword tweaks; a question is kept only when most of its marks match a current topic. Papers whose marks do not
add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
