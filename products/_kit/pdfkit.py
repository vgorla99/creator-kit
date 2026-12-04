"""Shared PDF product builder: Markdown pages -> one HTML page -> PDF.

Each product lives in products/<slug>/ with text/*.md, sources.md and a tiny
build/render.py + build/check.py that call this module. Brand colours, fonts
and names come from brand/brand.yaml (read through Node, which the kit already
needs). The PDF is printed by headless Chrome (or Edge / Chromium) and page
numbers are stamped with PyMuPDF.

Markdown supported: # ## ### headings, - and 1. lists, > quotes, | tables |,
![alt](image) lines, **bold**, *italic*, [text](https://link).
Tags: [S:key] -> a small "Source" label + the key; the key must be in sources.md.
Notes: <!-- REVIEW: text --> prints as a yellow note in drafts, dropped with --final.
Markers: <!-- safety --> on a page means it must have a "## Safety" section.

Self-check: python products/_kit/pdfkit.py --selftest
"""
from __future__ import annotations

import html
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Windows consoles default to cp1252, which can't print the check marks below.
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

KIT = Path(__file__).resolve().parent
REPO = KIT.parent.parent
TAG = re.compile(r"\[S:([^\]\s]+)\]")
SAFETY = re.compile(r"<!--\s*safety\s*-->", re.I)


# ── Brand ───────────────────────────────────────────────────────────────────
def load_brand() -> dict:
    """brand.yaml as a dict, parsed by the kit's own `yaml` package (no Python YAML dependency)."""
    file = REPO / os.environ.get("BRAND_FILE", "brand/brand.yaml")
    code = "import{parse}from'yaml';import{readFileSync}from'node:fs';process.stdout.write(JSON.stringify(parse(readFileSync(process.argv[1],'utf8'))))"
    r = subprocess.run(["node", "--input-type=module", "-e", code, str(file)], cwd=REPO, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit(f"Could not read {file}. Run `npm run brand:check` first.\n{r.stderr.strip()[-400:]}")
    return json.loads(r.stdout)


def product_info(brand: dict, slug: str) -> dict:
    """The offer.products entry with this slug, or a stand-in named after the folder."""
    for p in (brand.get("offer") or {}).get("products") or []:
        if p.get("slug") == slug:
            return p
    return {"name": slug.replace("-", " ").capitalize(), "type": "lead_magnet"}


# ── Chrome ──────────────────────────────────────────────────────────────────
def find_chrome() -> str:
    """Chrome, Edge or Chromium on Windows, macOS or Linux. CHROME_PATH wins if set."""
    if os.environ.get("CHROME_PATH"):
        return os.environ["CHROME_PATH"]
    system = platform.system()
    if system == "Windows":
        roots = [os.environ.get(k, "") for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
        tails = [r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe", r"Chromium\Application\chrome.exe"]
        paths = [str(Path(r) / t) for t in tails for r in roots if r]
    elif system == "Darwin":
        paths = [f"/Applications/{a}.app/Contents/MacOS/{a}" for a in ("Google Chrome", "Microsoft Edge", "Chromium")]
    else:
        paths = []
    paths += [p for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge") if (p := shutil.which(n))]
    for p in paths:
        if Path(p).exists():
            return p
    sys.exit("No Chrome, Edge or Chromium found. Install Google Chrome, or set CHROME_PATH to its program file.")


# ── Markdown ────────────────────────────────────────────────────────────────
def notes(text: str, final: bool) -> str:
    """<!-- REVIEW: x --> becomes a marker for inline(); every other HTML comment is dropped."""
    def one(m: re.Match[str]) -> str:
        body = " ".join(m[1].split())
        r = re.match(r"REVIEW:?\s*(.*)", body)
        return "" if final or not r else "{{REVIEW:" + r[1] + "}}"
    return re.sub(r"<!--(.*?)-->", one, text, flags=re.S)


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\{\{REVIEW:(.*?)\}\}", r'<span class="review">Review: \1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", s)
    s = TAG.sub(r'<span class="tag">Source</span><sup>\1</sup>', s)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def table(rows: list[str]) -> str:
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    head, *body = cells
    return ("<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</table>")


def md(text: str, base: Path) -> str:
    out: list[str] = []
    para: list[str] = []
    items: list[str] = []
    rows: list[str] = []
    kind = ""

    def flush() -> None:
        nonlocal kind
        if rows:
            out.append(table(rows))
            rows.clear()
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
        if items:
            out.append(f"<{kind}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{kind}>")
            items.clear()
        kind = ""

    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|"):
            if para or items:
                flush()
            rows.append(s)
            continue
        if rows:
            flush()
        h = re.match(r"(#{1,3})\s+(.*)", s)
        li = re.match(r"([-*]|\d+\.)\s+(.*)", s)
        im = re.fullmatch(r"!\[(.*?)\]\((.+?)\)", s)
        if im:
            flush()
            src = (base / im[2]).resolve().as_uri() if (base / im[2]).exists() else im[2]
            out.append(f'<figure><img src="{html.escape(src)}" alt="{html.escape(im[1])}">'
                       + (f"<figcaption>{inline(im[1])}</figcaption>" if im[1] else "") + "</figure>")
        elif h:
            flush()
            out.append(f'<h{len(h[1])} id="{slugify(h[2])}">{inline(h[2])}</h{len(h[1])}>')
        elif li:
            k = "ul" if li[1] in "-*" else "ol"
            if para or (items and k != kind):
                flush()
            kind = k
            items.append(li[2])
        elif s.startswith(">"):
            flush()
            out.append(f"<blockquote>{inline(s.lstrip('> '))}</blockquote>")
        elif not s:
            flush()
        elif items:
            items[-1] += " " + s
        else:
            para.append(s)
    flush()
    return "\n".join(out)


# ── Sources ─────────────────────────────────────────────────────────────────
def source_entries(sources: Path) -> dict[str, str]:
    """sources.md lines "- key: citation" at column 0. Indented lines (url, note) belong to the entry above."""
    if not sources.exists():
        return {}
    out: dict[str, str] = {}
    last = ""
    for line in sources.read_text(encoding="utf-8").splitlines():
        m = re.match(r"-\s+([^\s:]+):\s*(.*)", line)
        if m:
            last = m[1]
            out[last] = m[2].strip()
        elif last and line.startswith((" ", "\t")) and line.strip():
            out[last] += " " + line.strip().lstrip("- ")
    return out


# ── Page ────────────────────────────────────────────────────────────────────
def page_files(text_dir: Path) -> list[Path]:
    return sorted(text_dir.glob("*.md"))


def is_template_page(f: Path) -> bool:
    """00-* (intro) and 99-* (closing) pages are free-form; every other page follows the template."""
    return not f.name.startswith(("00-", "99-"))


def theme(brand: dict) -> tuple[str, str]:
    c = brand["visual"]["colors"]
    fonts = brand["visual"].get("fonts") or {}
    display, body = fonts.get("display", "Space Grotesk"), fonts.get("body", "Inter")
    fams = "&".join(f"family={f.replace(' ', '+')}:wght@400;600;700" for f in dict.fromkeys([display, body]))
    link = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fams}&display=block">'
    vars_ = ";".join(f"--{k}:{v}" for k, v in c.items())
    css = f":root{{{vars_};--display:'{display}',system-ui,sans-serif;--body:'{body}',system-ui,sans-serif}}"
    return link, css


def build_html(product: Path, brand: dict, final: bool) -> str:
    info = product_info(brand, product.name)
    name, pitch = info["name"], info.get("pitch", "")
    link, vars_css = theme(brand)
    mark = brand["visual"].get("wordmark") or {"prefix": brand["brand"]["name"], "suffix": ""}
    cover = (f'<section class="page cover"><p class="mark">{html.escape(mark["prefix"])}<span>{html.escape(mark.get("suffix", ""))}</span></p>'
             f'<h1>{html.escape(name)}</h1>' + (f'<p class="pitch">{html.escape(pitch)}</p>' if pitch and name.lower() not in pitch.lower() else "")
             + f'<p class="by">{html.escape(brand["brand"]["name"])} · {html.escape(brand["brand"]["handle"])}</p></section>')
    bodies = [md(notes(f.read_text(encoding="utf-8"), final), f.parent) for f in page_files(product / "text")]
    entries = source_entries(product / "sources.md")
    if entries:  # the source list closes the last page instead of taking a page of its own
        listing = ('<div class="sources"><h2>Sources</h2><ol>'
                   + "".join(f'<li><strong>{html.escape(k)}</strong>: {inline(v)}</li>' for k, v in entries.items()) + "</ol></div>")
        bodies = bodies[:-1] + [(bodies[-1] if bodies else "") + listing]
    pages = "".join(f'<section class="page">{b}</section>' for b in bodies)
    css = (KIT / "style.css").read_text(encoding="utf-8")
    lang = brand["brand"].get("language", "en")
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(name)}</title>{link}'
            f"<style>{vars_css}\n{css}</style></head><body>{cover}{pages}</body></html>")


def stamp(pdf: Path, footer: str) -> int:
    import pymupdf  # imported here so --selftest and check.py run without it

    doc = pymupdf.open(pdf)
    grey = (0.45, 0.45, 0.45)
    for i, pg in enumerate(doc):
        if i == 0:
            continue
        r = pg.rect
        pg.insert_text((40, r.height - 22), footer, fontsize=7, color=grey)
        pg.insert_text((r.width - 52, r.height - 22), str(i + 1), fontsize=7, color=grey)
    tmp = pdf.with_suffix(".tmp.pdf")
    doc.save(tmp, garbage=3, deflate=True)
    n = doc.page_count
    doc.close()
    tmp.replace(pdf)
    return n


def render(product: Path, argv: list[str]) -> Path:
    final = "--final" in argv
    out = (Path(argv[argv.index("--out") + 1]) if "--out" in argv else product / f"{product.name}.pdf").resolve()
    brand = load_brand()
    page = product / "build" / f"{product.name}.html"
    page.write_text(build_html(product, brand, final), encoding="utf-8")
    subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    "--virtual-time-budget=20000", f"--print-to-pdf={out}", page.as_uri()],
                   check=True, capture_output=True, timeout=240)
    domain = (brand.get("site") or {}).get("domain", "")
    footer = " · ".join(x for x in (brand["brand"]["name"], product_info(brand, product.name)["name"], domain) if x)
    n = stamp(out, footer)
    print(f"✔ {out.name}: {n} pages{'' if final else ' (draft: REVIEW notes shown, add --final to drop them)'}")
    return out


# ── Check ───────────────────────────────────────────────────────────────────
def headings(text: str) -> set[str]:
    return {m.strip() for m in re.findall(r"^##\s+(.+?)\s*$", text, re.M)}


def check(product: Path, page_headings: list[str]) -> list[str]:
    """Every [S:key] has a source, template pages have the template headings, safety pages have ## Safety."""
    problems: list[str] = []
    text_dir, sources = product / "text", product / "sources.md"
    keys = set(source_entries(sources))
    if not sources.exists():
        problems.append(f"sources.md is missing ({sources}): every [S:key] counts as missing")
    files = page_files(text_dir) if text_dir.is_dir() else []
    if not files:
        problems.append(f"no .md pages in {text_dir}")
    for f in files:
        text = f.read_text(encoding="utf-8")
        problems += [f"{f.name}: source '{k}' is not in sources.md" for k in TAG.findall(text) if k not in keys]
        if is_template_page(f):
            problems += [f"{f.name}: missing '## {h}'" for h in page_headings if h not in headings(text)]
        if SAFETY.search(text) and "Safety" not in headings(text):
            problems.append(f"{f.name}: marked <!-- safety --> but has no '## Safety' section")
    return problems


def run_check(product: Path, page_headings: list[str]) -> None:
    problems = check(product, page_headings)
    print("\n".join(f"✖ {p}" for p in problems) if problems else f"✔ {product.name}: sources, template headings and safety sections all pass")
    sys.exit(1 if problems else 0)


def selftest() -> None:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "demo"
        (p / "text").mkdir(parents=True)
        src = p / "sources.md"
        src.write_text("- a: A real source\n  url: https://example.com\n", encoding="utf-8")
        put = lambda name, body: (p / "text" / name).write_text(body, encoding="utf-8")  # noqa: E731
        put("00-intro.md", "Hello [S:a]\n")
        put("10-page.md", "## Tools\nx\n\n## Try this tonight\ny\n")
        assert check(p, ["Try this tonight"]) == [], check(p, ["Try this tonight"])
        assert source_entries(src) == {"a": "A real source url: https://example.com"}, source_entries(src)
        put("00-intro.md", "Claim [S:missing]\n")
        assert any("'missing'" in x for x in check(p, [])), "unknown source key must fail"
        put("00-intro.md", "Hello\n")
        put("10-page.md", "## Tools\nx\n")
        assert any("Try this tonight" in x for x in check(p, ["Try this tonight"])), "missing template heading must fail"
        put("99-end.md", "free form, no template\n")
        assert not any("99-end" in x for x in check(p, ["Tools"])), "99-* pages skip the template"
        put("10-page.md", "<!-- safety -->\n## Tools\nx\n")
        assert any("Safety" in x for x in check(p, ["Tools"])), "safety page without ## Safety must fail"
        put("10-page.md", "<!-- safety -->\n## Tools\nx\n\n## Safety\nCareful.\n")
        assert check(p, ["Tools"]) == [], check(p, ["Tools"])
        src.unlink()
        assert check(p, ["Tools"]), "missing sources.md must fail"
        assert check(Path(d) / "nope", []), "missing text folder must fail"
    assert "<strong>b</strong>" in md("**b** and *i*", Path(".")) and "<em>i</em>" in md("*i*", Path("."))
    assert 'class="review"' in inline(notes("x <!-- REVIEW: check --> y", False)) and "check" not in notes("<!-- REVIEW: check -->", True)
    assert "<table>" in md("| a | b |\n|---|---|\n| 1 | 2 |", Path("."))
    print("✔ pdfkit self-test passed")


def doctor() -> None:
    """For setup/doctor.mjs: is PyMuPDF importable and is a browser there to print with?"""
    import pymupdf  # noqa: F401  (fails here if missing)

    print(f"PyMuPDF {pymupdf.VersionBind}, browser {Path(find_chrome()).name}")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    if "--doctor" in sys.argv:
        doctor()
