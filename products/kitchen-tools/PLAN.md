# Plan: 10 tools you already have in your kitchen

Product: free PDF (lead magnet), keyword TOOLS, link https://kilnhour.example/free-guide (`brand/brand.yaml` → `offer.products`).
Reader: a beginner with a kitchen table and one free evening a week, no wheel, no kiln, no tools bought yet.
Goal: they make one small tray tonight with what's in the drawer, and they know where to ask when it cracks.

## Parts

| File | Part | Done when |
|---|---|---|
| `text/10-shape.md` | Rolling pin, tea towel, wooden spoon | 3 tools, one "Try this tonight" |
| `text/20-cut-and-join.md` | Butter knife, fork, cup of water, toothpick | 4 tools, safety section, slip explained |
| `text/30-smooth-and-dry.md` | Old credit card, sponge, plastic bag | 3 tools, safety section on dust |
| `text/99-next.md` | What next | one CTA per line, no sales pressure |

Order of work: one part at a time, each through the loop in `loop.md` (brief → report → review).

## Checks

- `python products/kitchen-tools/build/check.py` passes.
- `uv run products/kitchen-tools/build/render.py` makes the PDF; look at every page.
- The creator reads the draft PDF and says OK (human gate). Then render with `--final`.
