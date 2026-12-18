#!/usr/bin/env python3
"""Regenerate the homepage preview images in assets/previews/.

Screenshots each live page with headless Chrome, crops below the shared
header, and writes an 800x500 WebP with cwebp. Run after a page changes
enough that its preview looks stale:

    python3 scripts/build_previews.py            # all previews
    python3 scripts/build_previews.py maps lab-export   # just these
"""
import os
import subprocess
import sys
import tempfile

BASE = "https://bnelford.github.io/"
CHROME = os.environ.get(
    "CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "previews")
WIDTH, HEIGHT = 1280, 800   # crop box at desktop width, 16:10
HEADER = 158                # notice + suite nav + section subnav
TOGGLE = 120                # keeps the fixed Human/Machine toggle below the crop

# slug, path, extra offset below the header (to skip a page's intro)
PAGES = [
    ("maps", "focus-tools/schema-maps/FOCUS_Schema_Maps.html", 0),
    ("compare", "focus-tools/spec-compare/focus-spec-compare.html", 180),
    ("history", "focus-tools/column-history/focus-column-history.html", 200),
    ("changes", "focus-tools/change-map/focus-change-map.html", 600),
    ("graph", "focus-tools/column-graph/focus-column-graph.html", 0),
    ("refarch", "focus-tools/reference-architectures/focus-reference-architectures.html", 0),
    ("lab-export", "focus-tools/export-lab/focus-export-lab.html", 260),
    ("lab-pipeline", "focus-tools/pipeline-lab/focus-pipeline-lab.html", 330),
    ("lab-anomaly", "focus-tools/anomaly-lab/focus-anomaly-lab.html", 200),
    ("lab-allocation", "focus-tools/allocation-lab/focus-allocation-lab.html", 260),
    ("lab-unit-economics", "focus-tools/unit-economics-lab/focus-unit-economics-lab.html", 300),
    ("lab-commitment", "focus-tools/commitment-lab/focus-commitment-lab.html", 260),
    ("lab-forecast", "focus-tools/forecast-lab/focus-forecast-lab.html", 260),
    ("lab-reconciliation", "focus-tools/reconciliation-lab/focus-reconciliation-lab.html", 250),
    ("lab-semantic", "focus-tools/semantic-lab/focus-semantic-lab.html", 260),
    ("explainers", "focus-explainers/", 0),
    ("path30", "focus-explainers/intro/focus-30-day-path.html", 0),
    ("byrole", "focus-explainers/by-role/focus-by-role.html", 0),
    ("gaps", "focus-gap-analyses/", 0),
    ("gap-report", "focus-gap-analyses/analyses/AWS-FOCUS-Gap-Analysis.html", 0),
    ("landscape", "focus-ecosystem/focus-landscape.html", 0),
    ("readiness", "focus-ecosystem/FOCUS-Readiness-Landscape.html", 0),
    ("resindex", "focus-ecosystem/focus-index.html", 0),
    ("v15", "focus/focus-1-5/", 0),
]


def build(slug, path, offset, tmp):
    png = os.path.join(tmp, slug + ".png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-color-profile=srgb", "--blink-settings=preferredColorScheme=1",  # light, whatever the OS uses
                    f"--window-size={WIDTH},{HEADER + offset + HEIGHT + TOGGLE}",
                    "--virtual-time-budget=8000", f"--screenshot={png}", BASE + path],
                   check=True, capture_output=True)
    subprocess.run(["cwebp", "-quiet", "-q", "80", "-crop", "0", str(HEADER + offset), str(WIDTH), str(HEIGHT),
                    "-resize", "800", "500", png, "-o", os.path.join(OUT, slug + ".webp")], check=True)
    print("wrote", slug + ".webp")


def main():
    want = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for slug, path, offset in PAGES:
            if not want or slug in want:
                build(slug, path, offset, tmp)


if __name__ == "__main__":
    main()
