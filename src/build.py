"""Build the site: renders every page in src/pages/ into public/.

Usage (from the project folder):  python src/build.py

Only the .html files in public/ are generated. public/style.css and
public/main.js are hand-written and are never touched by this script.
"""
from pathlib import Path

from pages import home, legal, status

OUT = Path(__file__).resolve().parent.parent / "public"

def main():
    for module in (home, legal, status):
        for fname, html in module.PAGES.items():
            (OUT / fname).write_text(html, encoding="utf-8", newline="\n")
            print(f"wrote public/{fname} ({len(html):,} chars)")

if __name__ == "__main__":
    main()
