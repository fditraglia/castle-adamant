#!/usr/bin/env python3
"""Convert an academic PDF to annotated markdown using Marker.

Usage:
    uv run python scripts/convert_paper.py paper.pdf
    uv run python scripts/convert_paper.py paper.pdf -o output/
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# Marker inserts {page_id} followed by 48 dashes as page separators
PAGE_SEP_PATTERN = re.compile(r"\n\n\{(\d+)\}-{48}\n\n")


def run_marker(pdf_path: Path, output_dir: Path) -> Path:
    """Run marker_single with pagination enabled, return path to output markdown."""
    # Write a temporary config to enable paginate_output
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False
    ) as config_file:
        json.dump({"paginate_output": True}, config_file)
        config_path = config_file.name

    try:
        result = subprocess.run(
            [
                "marker_single",
                str(pdf_path),
                "--output_format", "markdown",
                "--output_dir", str(output_dir),
                "--config_json", config_path,
            ],
            capture_output=True,
            text=True,
        )
    finally:
        Path(config_path).unlink(missing_ok=True)

    if result.returncode != 0:
        print(f"Marker failed:\n{result.stderr}", file=sys.stderr)
        sys.exit(1)

    # Marker creates output_dir/stem/stem.md
    stem = pdf_path.stem
    md_file = output_dir / stem / f"{stem}.md"

    if not md_file.exists():
        print(f"Expected output not found: {md_file}", file=sys.stderr)
        sys.exit(1)

    return md_file


def insert_page_markers(text: str) -> str:
    """Replace Marker's page separators with <!-- p.N --> comments."""
    # Handle the case where the document starts with a page separator
    text = re.sub(r"^\n*\{(\d+)\}-{48}\n\n", r"<!-- p.\1 -->\n\n", text)

    # Replace remaining page separators
    text = PAGE_SEP_PATTERN.sub(r"\n\n<!-- p.\1 -->\n\n", text)

    return text


def main():
    parser = argparse.ArgumentParser(
        description="Convert an academic PDF to annotated markdown using Marker."
    )
    parser.add_argument("pdf", type=Path, help="Path to the PDF file")
    parser.add_argument(
        "-o", "--output-dir", type=Path, default=None,
        help="Output directory (default: same directory as PDF)",
    )
    args = parser.parse_args()

    pdf_path = args.pdf.resolve()
    if not pdf_path.exists():
        print(f"Error: {pdf_path} does not exist", file=sys.stderr)
        sys.exit(1)

    output_dir = (args.output_dir or pdf_path.parent).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Converting {pdf_path.name}...")
    md_file = run_marker(pdf_path, output_dir)

    # Post-process: replace page separators with readable markers
    text = md_file.read_text()
    text = insert_page_markers(text)
    md_file.write_text(text)

    print(f"Output: {md_file}")


if __name__ == "__main__":
    main()
