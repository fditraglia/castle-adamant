"""Extract main content from HTML files using trafilatura and write markdown."""
import sys
from pathlib import Path
import trafilatura

html_dir = Path(__file__).parent / "html"
for html_file in sorted(html_dir.glob("*.html")):
    raw = html_file.read_text(encoding="utf-8", errors="replace")
    extracted = trafilatura.extract(
        raw,
        output_format="markdown",
        include_comments=False,
        include_tables=True,
        include_links=True,
        favor_precision=False,
    )
    out = html_dir / (html_file.stem + ".extracted.md")
    if extracted:
        out.write_text(extracted, encoding="utf-8")
        print(f"{html_file.stem}: {len(extracted.split())} words")
    else:
        print(f"{html_file.stem}: EXTRACTION FAILED")
