#!/usr/bin/env python3
"""Convert an academic PDF to annotated markdown using Marker.

Usage:
    convert-paper paper.pdf
    convert-paper paper.pdf -o output/
"""

import argparse
import os
import re
import sys
from pathlib import Path

# Suppress noisy warnings before importing marker
os.environ["GRPC_VERBOSITY"] = "ERROR"
os.environ["GLOG_minloglevel"] = "2"
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

# Marker inserts {page_id} followed by 48 dashes as page separators
PAGE_SEP_PATTERN = re.compile(r"\n\n\{(\d+)\}-{48}\n\n")


def run_marker(pdf_path: Path, output_dir: Path) -> Path:
    """Run Marker with pagination enabled, return path to output markdown."""
    from marker.converters.pdf import PdfConverter
    from marker.models import create_model_dict
    from marker.output import save_output

    models = create_model_dict()

    config = {"paginate_output": True}

    converter = PdfConverter(
        config=config,
        artifact_dict=models,
        processor_list=None,
        renderer="marker.renderers.markdown.MarkdownRenderer",
    )
    rendered = converter(str(pdf_path))

    stem = pdf_path.stem
    out_folder = output_dir / stem
    out_folder.mkdir(parents=True, exist_ok=True)
    save_output(rendered, str(out_folder), stem)

    md_file = out_folder / f"{stem}.md"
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
