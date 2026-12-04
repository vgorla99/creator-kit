# PDF product builder: your method as a branded guide

A free guide is the thing people comment a keyword for. Later, a longer guide can be the thing they pay for. The `/product-builder` skill turns what you know into a short PDF in your brand's colours and fonts, with a source behind every claim that isn't your own experience.

![Pages of the Kiln Hour example guide](../assets/readme/pdf-guide.jpg)

## What you need

- The kit set up (`npm run doctor` shows everything green).
- Google Chrome, Microsoft Edge or Chromium. The builder prints the PDF with it. Windows already has Edge.
- `uv` (setup installs it). It fetches PyMuPDF, the library that adds page numbers, the first time you build.

## Make one

1. In Claude Code, type `/product-builder`.
2. Answer the questions: the name, who it's for, what they can do when they finish, and the parts.
3. Read the plan it shows you and say OK.
4. It writes the pages one part at a time, checks them and prints a draft PDF. Questions it has for you show up as yellow notes in the draft.
5. Read the whole PDF. When you say OK, it prints the final version without the notes.

## What's in a product folder

```
products/kitchen-tools/
├─ PLAN.md        who it's for, the parts, when each part is done
├─ DESIGN.md      page size, look, the page template, safety pages
├─ voice.md       how the guide sounds, from your brand file
├─ sources.md     every source: - key: citation, with its link
├─ loop.md        brief → report → review for each part
├─ text/          one Markdown file per page
└─ build/         render.py (makes the PDF) and check.py (checks the text)
```

## Build it yourself

```
python products/kitchen-tools/build/check.py
uv run products/kitchen-tools/build/render.py
```

`check.py` checks three things: every `[S:key]` has a line in `sources.md`, every template page has its headings, and every page marked `<!-- safety -->` has a `## Safety` section. `render.py` writes `products/kitchen-tools/kitchen-tools.pdf`; add `--final` to drop the review notes.

The PDF isn't saved in git, only the text. Rebuild it any time you change a page or your brand colours.

## Writing rules the builder follows

- Your own experience needs no source. Facts from elsewhere get `[S:key]`, and the source has to say what the page says.
- Pages that involve blades, heat, dust, food or physical strain get a safety section.
- Links and prices come only from `brand/brand.yaml`.

Next: send it to people automatically with [comment-to-DM](dm-automation.md), and pick where to sell a paid version in [selling.md](selling.md).
