# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24"]
# ///
"""Render this product to <slug>.pdf.

Usage:  uv run products/kitchen-tools/build/render.py [--final] [--out FILE.pdf]
        (or: python products/kitchen-tools/build/render.py, with PyMuPDF installed)
"""
import sys
from pathlib import Path

PRODUCT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PRODUCT.parent / "_kit"))
from pdfkit import render  # noqa: E402

render(PRODUCT, sys.argv[1:])
