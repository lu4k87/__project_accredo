#!/usr/bin/env python3
"""Phasen-Badges für den Moodle-Kurs „ACCREDO“ erzeugen.

Schreibt badges/phase-<n>.svg (Quelle) und badges/phase-<n>.png (3-fach, zum Hochladen
in Moodle). PNG per Headless Chrome, damit die Schrift überall gleich aussieht.
Aufruf: python3 moodle/make_badges.py
"""
import subprocess
import tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parent / "badges"
SCALE = 3  # PNG-Auflösung: 72×96 → 216×288 px, scharf auf HiDPI-Bildschirmen

# Farben = Tokens der Projektseite (index.html: --accent, --accent-soft, --accent-soft-border)
ACCENT, SOFT, SOFT_BORDER, ICON = "#1f5fd1", "#e6eefc", "#bfd2f6", "#1a4aa6"

# Titel wie Phasen-Tabelle in MOODLE_KURS.md; Icons im 24er-Raster, Strich 1.8 (Linien-Icons wie auf der Projektseite)
PHASES = {
    1: ("Initiierung", '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 20.5 20.5"/>'),
    2: ("Curriculum & PO", '<path d="M3.5 5.5c2.8-1.2 5.8-1 8.5.6 2.7-1.6 5.7-1.8 8.5-.6v13.6c-2.8-1.2-5.8-1-8.5.6-2.7-1.6-5.7-1.8-8.5-.6Z"/><path d="M12 6.1v13.6"/>'),
    3: ("Recht & Gremien", '<path d="M12 3.5v16.5M7.5 20h9M4.5 7h15"/><path d="M4.5 7 2 13h5Z"/><path d="M19.5 7 17 13h5Z"/><path d="M2 13a2.5 2.5 0 0 0 5 0M17 13a2.5 2.5 0 0 0 5 0"/>'),
    4: ("Selbstbericht", '<path d="M6 3h8l4 4v14H6Z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>'),
    5: ("Begutachtung", '<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.6"/><path d="M15.6 14.4A4.6 4.6 0 0 1 21.5 19"/>'),
    6: ("Antrag & Entscheidung", '<circle cx="12" cy="9" r="5.5"/><path d="M9.8 9.2l1.5 1.5 3-3"/><path d="M8.6 13.4 7.2 21 12 18.6 16.8 21l-1.4-7.6"/>'),
}


def svg(n: int) -> str:
    title, icon = PHASES[n]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 96" width="72" height="96" role="img" aria-label="Phase {n} · {title.replace('&', '&amp;')}">
  <rect x="0.5" y="0.5" width="71" height="95" rx="12" fill="{SOFT}" stroke="{SOFT_BORDER}"/>
  <path d="M12 0.5h48a11.5 11.5 0 0 1 11.5 11.5v44H0.5V12A11.5 11.5 0 0 1 12 0.5Z" fill="{ACCENT}"/>
  <text x="36" y="19" text-anchor="middle" font-family="Roboto, Arial, sans-serif" font-size="10" font-weight="700" letter-spacing="1.4" fill="#ffffff">PHASE</text>
  <text x="36" y="49" text-anchor="middle" font-family="Roboto, Arial, sans-serif" font-size="30" font-weight="700" fill="#ffffff">{n}</text>
  <g transform="translate(24 64)" fill="none" stroke="{ICON}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
</svg>
"""


def render_png(svg_path: Path, png_path: Path) -> None:
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run(
            ["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
             f"--user-data-dir={profile}", "--default-background-color=00000000",
             f"--force-device-scale-factor={SCALE}", "--window-size=72,96",
             f"--screenshot={png_path}", svg_path.as_uri()],
            check=True, capture_output=True, timeout=60)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for n in PHASES:
        s, p = OUT / f"phase-{n}.svg", OUT / f"phase-{n}.png"
        s.write_text(svg(n), encoding="utf-8")
        render_png(s, p)
        print(p.relative_to(OUT.parent.parent))


if __name__ == "__main__":
    main()
