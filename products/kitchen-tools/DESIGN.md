# Design: 10 tools you already have in your kitchen

- Size: A4 portrait, 4 pages after the cover. The source list closes the last page.
- Look: the brand file decides it. Cover on `tertiary` with the wordmark, pages on `light`, headings in the display font, a `primary` accent bar on the left. No photos in v1.
- Page template (checked by `build/check.py`): every page except `00-*` and `99-*` has numbered `### ` tools and ends with `## Try this tonight`.
- Safety: a page that mentions knives, dust, heat or food contact starts with `<!-- safety -->` and has a `## Safety` section.
- Claims: anything that isn't the creator's own experience carries `[S:key]`, and the key is in `sources.md`.
