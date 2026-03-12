"""Resolve raw citation keys in markdown using a .bbl file.

For arXiv papers where no .bib file is available, Pandoc leaves citation
keys unresolved. This script parses the .bbl to extract key → author-year
mappings and replaces raw keys in the markdown with formatted citations.

Handles both natbib and biblatex .bbl formats.
"""

import argparse
import re
import sys
from pathlib import Path


def parse_bbl_natbib(text: str) -> dict[str, str]:
    """Parse natbib-style .bbl: \\bibitem[Author(Year)]{key}"""
    entries = {}
    for m in re.finditer(
        r"\\bibitem\[([^\]]+)\]\{([^}]+)\}", text
    ):
        display, key = m.group(1), m.group(2)
        # natbib format: "Author(Year)" or "Author and Author(Year)"
        # Extract author and year parts
        year_match = re.search(r"\((\d{4}[a-z]?)\)", display)
        if year_match:
            year = year_match.group(1)
            author = display[: year_match.start()].strip().rstrip(",")
            entries[key] = {"author": author, "year": year}
        else:
            # Fallback: use the whole display string
            entries[key] = {"display": display.strip()}
    return entries


def parse_bbl_biblatex(text: str) -> dict[str, str]:
    """Parse biblatex-style .bbl: \\entry{key}{type}{} with name/date fields."""
    entries = {}
    # Split into entry blocks
    for m in re.finditer(
        r"\\entry\{([^}]+)\}\{[^}]*\}\{[^}]*\}(.*?)\\endentry",
        text,
        re.DOTALL,
    ):
        key = m.group(1)
        block = m.group(2)

        # Extract last name from the first name entry
        author = None
        name_match = re.search(
            r"\\name\{author\}.*?\\strng\{hash\}|"
            r"\\field\{sortinit\}\{.\}.*?\\field\{labelnamesource\}",
            block,
            re.DOTALL,
        )
        family_match = re.search(r"\{family=\{([^}]+)\}", block)
        if family_match:
            author = family_match.group(1)
            # Check for multiple authors
            family_all = re.findall(r"\{family=\{([^}]+)\}", block)
            if len(family_all) == 2:
                author = f"{family_all[0]} and {family_all[1]}"
            elif len(family_all) > 2:
                author = f"{family_all[0]} et al."

        # Extract year
        year = None
        year_match = re.search(r"\\field\{year\}\{(\d{4})\}", block)
        if year_match:
            year = year_match.group(1)

        if author and year:
            entries[key] = {"author": author, "year": year}
    return entries


def parse_bbl(path: Path) -> dict[str, dict]:
    """Auto-detect .bbl format and parse."""
    text = path.read_text(encoding="utf-8", errors="replace")

    if "\\entry{" in text:
        return parse_bbl_biblatex(text)
    elif "\\bibitem" in text:
        return parse_bbl_natbib(text)
    else:
        print(f"Warning: could not detect .bbl format in {path}", file=sys.stderr)
        return {}


def format_cite(entry: dict, style: str) -> str:
    """Format a citation entry as text.

    style: 'textual' for Author (Year), 'parenthetical' for (Author, Year)
    """
    if "display" in entry:
        if style == "parenthetical":
            return f"({entry['display']})"
        return entry["display"]

    author, year = entry["author"], entry["year"]
    if style == "textual":
        return f"{author} ({year})"
    else:
        return f"({author}, {year})"


def resolve_citations(md: str, entries: dict[str, dict]) -> str:
    """Replace raw citation keys in markdown with formatted citations."""

    # Pattern 1: Pandoc sometimes leaves \cite commands as raw LaTeX
    # \citet{key} → Author (Year)
    def replace_citet(m):
        keys = m.group(1).split(",")
        parts = []
        for k in keys:
            k = k.strip()
            if k in entries:
                parts.append(format_cite(entries[k], "textual"))
            else:
                parts.append(k)
        return "; ".join(parts)

    # \citep{key} → (Author, Year)
    def replace_citep(m):
        keys = m.group(1).split(",")
        parts = []
        for k in keys:
            k = k.strip()
            if k in entries:
                e = entries[k]
                if "display" in e:
                    parts.append(e["display"])
                else:
                    parts.append(f"{e['author']}, {e['year']}")
            else:
                parts.append(k)
        return "(" + "; ".join(parts) + ")"

    # \cite{key} → (Author, Year) by default
    def replace_cite(m):
        return replace_citep(m)

    md = re.sub(r"\\citet\{([^}]+)\}", replace_citet, md)
    md = re.sub(r"\\citep\{([^}]+)\}", replace_citep, md)
    md = re.sub(r"\\cite\{([^}]+)\}", replace_cite, md)

    # Pattern 2: Pandoc may have already stripped the \cite command and left
    # bare keys or bracketed keys like [smith2024] or smith2024
    # This is harder to do safely without false positives, so we only do it
    # for keys that look like citation keys (author+year pattern) and appear
    # in our entries dict.
    for key in entries:
        # Replace [key] with (Author, Year) — likely a numeric-style citation
        md = md.replace(f"[{key}]", f"({format_cite(entries[key], 'parenthetical').strip('()')})")

    return md


def main():
    parser = argparse.ArgumentParser(
        description="Resolve citation keys in markdown using a .bbl file"
    )
    parser.add_argument("markdown", type=Path, help="Input markdown file")
    parser.add_argument("bbl", type=Path, help="Input .bbl file")
    parser.add_argument(
        "-o", "--output", type=Path, default=None,
        help="Output file (default: overwrite input)"
    )
    args = parser.parse_args()

    if not args.markdown.exists():
        print(f"Error: {args.markdown} not found", file=sys.stderr)
        sys.exit(1)
    if not args.bbl.exists():
        print(f"Error: {args.bbl} not found", file=sys.stderr)
        sys.exit(1)

    entries = parse_bbl(args.bbl)
    if not entries:
        print("Warning: no bibliography entries parsed from .bbl", file=sys.stderr)
        sys.exit(1)

    print(f"Parsed {len(entries)} bibliography entries from {args.bbl}")

    md = args.markdown.read_text(encoding="utf-8")
    resolved = resolve_citations(md, entries)

    out = args.output or args.markdown
    out.write_text(resolved, encoding="utf-8")
    print(f"Wrote resolved markdown to {out}")


if __name__ == "__main__":
    main()
