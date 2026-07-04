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


def _clean_author(s: str) -> str:
    """Strip LaTeX cruft from an author string and normalize whitespace."""
    s = re.sub(r"\\protect\b", "", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)  # drop stray control words (e.g. \emph)
    s = s.replace("~", " ").replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip().rstrip(",")
    return s


def parse_bbl_natbib(text: str) -> dict[str, str]:
    """Parse natbib-style .bbl.

    Handles both the plain ``\\bibitem[Author(Year)]{key}`` form and the
    ``\\bibitem[\\citeauthoryear{full}{abbrev}{year}]{key}`` form emitted by
    many .bst styles (where the year is in braces, not parentheses).
    """
    entries = {}
    for m in re.finditer(r"\\bibitem\[([^\]]+)\]\{([^}]+)\}", text):
        display, key = m.group(1), m.group(2)
        # Format A: \citeauthoryear{full}{abbrev}{year} — use the abbrev form.
        cay = re.search(
            r"\\citeauthoryear\{.*?\}\{([^{}]*)\}\{(\d{4}[a-z]?)\}",
            display, re.DOTALL,
        )
        if cay:
            entries[key] = {"author": _clean_author(cay.group(1)), "year": cay.group(2)}
            continue
        # Format B: "Author(Year)" / "Author and Author(Year)".
        year_match = re.search(r"\((\d{4}[a-z]?)\)", display)
        if year_match:
            entries[key] = {
                "author": _clean_author(display[: year_match.start()]),
                "year": year_match.group(1),
            }
        # else: unparseable display — skip it, so the raw [@key] survives in the
        # text rather than injecting LaTeX cruft.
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
        family_match = re.search(r"family=\{([^}]+)\}", block)
        if family_match:
            author = family_match.group(1)
            # Check for multiple authors
            family_all = re.findall(r"family=\{([^}]+)\}", block)
            if len(family_all) == 2:
                author = f"{family_all[0]} and {family_all[1]}"
            elif len(family_all) > 2:
                author = f"{family_all[0]} et al."

        # Extract year
        year = None
        year_match = re.search(r"\\field\{(?:year|date)\}\{(\d{4})", block)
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

    # Pattern 2: Pandoc citation syntax (the common case — Pandoc converts
    # \citep/\citet to [@key], [@k1; @k2], [-@key], or bare @key / -@key).
    def _one(sign: str, key: str, textual: bool) -> str:
        e = entries[key]
        if "display" in e:
            return e["display"]
        if sign == "-":  # author suppressed → year only
            return e["year"]
        return f"{e['author']} ({e['year']})" if textual else f"{e['author']}, {e['year']}"

    # A citation key is either bare (may contain hyphens) or, when it holds
    # special characters, Pandoc brace-wraps it: @{d'haultfouille2012}.
    KEY = r"(?:\{[^}]+\}|[\w:-]+)"

    # Bracketed groups: [@k], [-@k], [@k1; @k2 ...] → (Author, Year; ...)
    def replace_bracket(m):
        keys = [(s, k.strip("{}")) for s, k in re.findall(r"(-?)@(" + KEY + r")", m.group(0))]
        if not any(k in entries for _, k in keys):
            return m.group(0)  # nothing resolvable; leave untouched
        parts = [_one(s, k, textual=False) if k in entries else k for s, k in keys]
        return "(" + "; ".join(parts) + ")"

    md = re.sub(r"\[(?:-?@" + KEY + r"(?:\s*;\s*)?)+\]", replace_bracket, md)

    # Bare author-in-text keys: @key → Author (Year); -@key → Year.
    def replace_bare(m):
        sign, key = m.group(1), m.group(2).strip("{}")
        if key not in entries:
            return m.group(0)
        if sign == "-" and "display" not in entries[key]:
            return entries[key]["year"]
        return _one(sign, key, textual=True)

    md = re.sub(r"(?<![\w@\[])(-?)@(" + KEY + r")", replace_bare, md)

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
