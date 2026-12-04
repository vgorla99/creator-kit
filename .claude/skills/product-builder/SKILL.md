---
name: product-builder
description: Turn the creator's method into a branded PDF guide (free lead magnet or paid product) in products/<slug>/, written part by part with sources, checked by check.py and printed by render.py in the brand's colours and fonts. Use when someone types /product-builder, asks for a free guide, a PDF, a lead magnet, an ebook, a handbook, a workbook or "something to give people who comment".
---

# Product builder

You help a non-developer turn what they know into a short, good-looking PDF. They bring the method; you plan, write in their voice, source the claims, check and print. Be brief and plain. Run commands from the Creator Kit folder.

## Read first

- `brand/brand.yaml`: `brand`, `voice`, `visual` (colours and fonts come from here automatically), `offer.products`.
- The example: `products/kitchen-tools/` (Kiln Hour's free guide). Copy its shape, never its text.

## 1. Pin down the product

One question at a time:
1. What is it called, and who is it for? (e.g. *10 tools you already have in your kitchen*, for beginners with a kitchen table)
2. What should the reader be able to do when they finish? One sentence.
3. Free (lead magnet) or paid? Free guides stay at 3 to 6 pages. Paid ones can be longer, but plan them in parts of 2 to 4 pages.
4. Which parts? Suggest a list and let them change it.

If the product is not in `offer.products` yet, suggest `/brand-intake` to add it with a `slug`; the folder name must match the slug.

## 2. Make the folder

`products/<slug>/` with:
- `PLAN.md`: reader, goal, a table of parts (file, content, "done when"), the checks.
- `DESIGN.md`: page size, look (from the brand), the page template, which pages are safety pages.
- `voice.md`: 4 to 6 rules from `voice` in brand.yaml, with examples in their words.
- `sources.md`: one `- key: citation` line per source, with `url:` and `supports:` indented under it.
- `text/NN-name.md`: one file per page. `00-*` and `99-*` are free-form (intro, closing); every other page follows the template.
- `build/render.py` and `build/check.py`: copy the two files from `products/kitchen-tools/build/` and change only `PAGE_HEADINGS` in check.py to the template's headings.
- `loop.md`: the build log.

**Stop: show the creator PLAN.md and DESIGN.md and wait for their OK before writing any page.**

## 3. Write each part: brief → report → review

For each part in PLAN.md:
1. **Brief**: what the part covers, the template headings, which claims need a source, safety yes or no.
2. **Write** it. If `superpowers:subagent-driven-development` is installed, give the brief to a fresh agent and have another agent review the result. If not, write it yourself and then review it as a separate step.
3. **Review** against: the brief, `voice.md`, the template, and every claim. A claim that isn't the creator's own experience needs `[S:key]` with a real source you opened and read. Never invent a source, a study or a number; if you can't find one, write the sentence as the creator's experience or cut it.
4. Log brief, report and review in `loop.md` in one or two lines each.

Rules for the text:
- Safety: a page that involves blades, heat, dust, chemicals, food, exercise load or anything that could hurt someone starts with `<!-- safety -->` and has a `## Safety` section.
- Questions for the creator go in `<!-- REVIEW: ... -->`. They print as yellow notes in drafts and disappear with `--final`.
- Run every page through the `humanizer` skill if it is installed.
- Brand words, links and prices only from brand.yaml.

## 4. Check and print

```
python products/<slug>/build/check.py
uv run products/<slug>/build/render.py
```

`check.py` must print ✔. `render.py` writes `products/<slug>/<slug>.pdf` (uv installs PyMuPDF the first time; plain `python` works too if PyMuPDF is installed). It finds Chrome, Edge or Chromium by itself; if it can't, set `CHROME_PATH`. Open the PDF and look at every page before showing it.

## 5. Human gate

Show the creator the PDF and ask them to read all of it. Nothing is done until they say OK. Then:

```
uv run products/<slug>/build/render.py --final
```

Tell them where the PDF is and what's next: upload it to their checkout or email tool (see `docs/selling.md`) and point the DM keyword at it (`/dm-autoreplies`). The PDF itself is not committed to git; the text is.
