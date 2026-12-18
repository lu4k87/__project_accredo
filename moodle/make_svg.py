#!/usr/bin/env python3
"""Ablauf-Grafik als SVG erzeugen (gestochen scharf in Moodle, jede Zoomstufe).

ablauf.html → PDF (Headless Chrome) → ablauf.svg (PyMuPDF); Schrift wird zu Pfaden,
damit das SVG ohne Schriftdateien überall gleich aussieht (auch als <img> in Moodle).
Aufruf: python3 moodle/make_svg.py  (braucht `pip install pymupdf`, Chrome über $CHROME)
"""
import os
import subprocess
import tempfile
from pathlib import Path

import fitz  # PyMuPDF

HERE = Path(__file__).resolve().parent
W_PX, H_PX = 2400, 1273  # Format wie ablauf.png (halbe Pixelzahl); @page in ablauf.html ist höher, dann Zuschnitt
PT = 0.75  # 1 CSS-px = 0,75 pt

with tempfile.TemporaryDirectory() as tmp:
    pdf = Path(tmp) / "ablauf.pdf"
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless=new", "--no-pdf-header-footer",
                    "--virtual-time-budget=3000", f"--print-to-pdf={pdf}", (HERE / "ablauf.html").as_uri()],
                   check=True, capture_output=True)
    doc = fitz.open(pdf)
    assert len(doc) == 1, f"Grafik läuft über {len(doc)} Seiten → @page-Höhe in ablauf.html erhöhen"
    page = doc[0]
    page.set_cropbox(fitz.Rect(0, 0, W_PX * PT, H_PX * PT))
    (HERE / "ablauf.svg").write_text(page.get_svg_image(text_as_path=True))
print("moodle/ablauf.svg geschrieben")
