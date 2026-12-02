"""Check this product's text: sources, template headings, safety sections.

Usage:  python products/kitchen-tools/build/check.py
"""
import sys
from pathlib import Path

PRODUCT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PRODUCT.parent / "_kit"))
from pdfkit import run_check  # noqa: E402

# Every page except 00-* and 99-* must have these "## " headings (see DESIGN.md).
PAGE_HEADINGS = ["Try this tonight"]

run_check(PRODUCT, PAGE_HEADINGS)
