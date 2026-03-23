#!/usr/bin/env python3
"""Benchmark PDF-to-markdown converters against LaTeX-derived ground truth.

Downloads arXiv papers (PDF + LaTeX source), converts via each tool,
and scores against Pandoc-converted LaTeX as ground truth.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

# Suppress noisy warnings before importing heavy libs
os.environ["GRPC_VERBOSITY"] = "ERROR"
os.environ["GLOG_minloglevel"] = "2"
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

try:
    import tomllib
except ImportError:
    import tomli as tomllib  # Python < 3.11

BENCHMARKS_DIR = Path(__file__).parent
RESULTS_DIR = BENCHMARKS_DIR / "results"
PAPERS_FILE = BENCHMARKS_DIR / "papers.toml"


# ---------------------------------------------------------------------------
# Download helpers
# ---------------------------------------------------------------------------

def download_file(url: str, dest: Path) -> None:
    """Download a URL to a local file."""
    import urllib.request
    print(f"  Downloading {url}")
    urllib.request.urlretrieve(url, dest)


def download_arxiv(arxiv_id: str, work_dir: Path) -> tuple[Path, Path]:
    """Download PDF and LaTeX source for an arXiv paper.

    Returns (pdf_path, source_dir).
    """
    pdf_path = work_dir / f"{arxiv_id}.pdf"
    source_archive = work_dir / "source.tar.gz"

    download_file(f"https://arxiv.org/pdf/{arxiv_id}", pdf_path)
    download_file(f"https://arxiv.org/e-print/{arxiv_id}", source_archive)

    # Extract source
    source_dir = work_dir / "source"
    source_dir.mkdir(exist_ok=True)

    try:
        with tarfile.open(source_archive) as tar:
            tar.extractall(source_dir, filter="data")
    except (tarfile.TarError, Exception):
        # Might be a single .tex file, not a tarball
        shutil.move(source_archive, source_dir / "main.tex")

    return pdf_path, source_dir


def find_main_tex(source_dir: Path) -> Path | None:
    """Find the main .tex file (the one with \\documentclass)."""
    for tex_file in source_dir.rglob("*.tex"):
        try:
            content = tex_file.read_text(encoding="utf-8", errors="replace")
            if r"\documentclass" in content:
                return tex_file
        except Exception:
            continue
    # Fallback: any .tex file
    tex_files = list(source_dir.rglob("*.tex"))
    return tex_files[0] if tex_files else None


# ---------------------------------------------------------------------------
# Ground truth: LaTeX → markdown via Pandoc
# ---------------------------------------------------------------------------

def convert_latex_to_markdown(tex_file: Path, source_dir: Path, output_path: Path) -> None:
    """Convert LaTeX to markdown using Pandoc, then resolve citations if needed."""
    # Find .bib or .bbl files
    bib_files = list(source_dir.rglob("*.bib"))
    bbl_files = list(source_dir.rglob("*.bbl"))

    # Build Pandoc command
    cmd = [
        "pandoc", str(tex_file),
        "--from", "latex",
        "--to", "markdown",
        "--wrap=none",
        "--markdown-headings=atx",
        f"--resource-path={source_dir}",
        "-o", str(output_path),
    ]

    if bib_files:
        cmd.append("--citeproc")
        for bib in bib_files:
            cmd.extend(["--bibliography", str(bib)])

    print(f"  Running Pandoc: {' '.join(cmd[:6])}...")
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=source_dir)
    if result.returncode != 0:
        print(f"  Pandoc warning/error: {result.stderr[:500]}", file=sys.stderr)

    # If no .bib but .bbl exists, resolve citations post-hoc
    if not bib_files and bbl_files and output_path.exists():
        from scripts.resolve_bbl_citations import parse_bbl, resolve_citations
        for bbl in bbl_files:
            entries = parse_bbl(bbl)
            if entries:
                md = output_path.read_text(encoding="utf-8")
                md = resolve_citations(md, entries)
                output_path.write_text(md, encoding="utf-8")
                print(f"  Resolved {len(entries)} citations from {bbl.name}")
                break


# ---------------------------------------------------------------------------
# Marker conversion
# ---------------------------------------------------------------------------

def convert_with_marker(pdf_path: Path, output_path: Path) -> float:
    """Convert PDF to markdown with Marker. Returns elapsed seconds."""
    from marker.converters.pdf import PdfConverter
    from marker.models import create_model_dict
    from marker.output import save_output

    models = create_model_dict()
    config = {"paginate_output": False}  # no page markers for benchmark
    converter = PdfConverter(
        config=config,
        artifact_dict=models,
        processor_list=None,
        renderer="marker.renderers.markdown.MarkdownRenderer",
    )

    start = time.perf_counter()
    rendered = converter(str(pdf_path))
    elapsed = time.perf_counter() - start

    # Save output
    tmp_dir = output_path.parent / "_marker_tmp"
    tmp_dir.mkdir(exist_ok=True)
    save_output(rendered, str(tmp_dir), pdf_path.stem)

    # Find the generated markdown
    md_file = tmp_dir / f"{pdf_path.stem}.md"
    if md_file.exists():
        shutil.copy(md_file, output_path)
    shutil.rmtree(tmp_dir, ignore_errors=True)

    return elapsed


# ---------------------------------------------------------------------------
# MinerU conversion
# ---------------------------------------------------------------------------

def convert_with_mineru(pdf_path: Path, output_path: Path) -> float:
    """Convert PDF to markdown with MinerU CLI. Returns elapsed seconds."""
    tmp_dir = output_path.parent / "_mineru_tmp"
    tmp_dir.mkdir(exist_ok=True)

    cmd = ["mineru", "-p", str(pdf_path), "-o", str(tmp_dir)]

    start = time.perf_counter()
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    elapsed = time.perf_counter() - start

    if result.returncode != 0:
        print(f"  MinerU error: {result.stderr[:500]}", file=sys.stderr)

    # MinerU outputs to a subdirectory; find the .md file
    md_files = list(tmp_dir.rglob("*.md"))
    if md_files:
        # Pick the main output (usually the largest .md file)
        main_md = max(md_files, key=lambda f: f.stat().st_size)
        shutil.copy(main_md, output_path)

    shutil.rmtree(tmp_dir, ignore_errors=True)
    return elapsed


# ---------------------------------------------------------------------------
# Metrics
# ---------------------------------------------------------------------------

def strip_formatting(text: str) -> str:
    """Strip markdown and LaTeX formatting, return plain words."""
    # Remove LaTeX math blocks
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.DOTALL)
    text = re.sub(r"\$.*?\$", " ", text)
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.DOTALL)
    text = re.sub(r"\\\(.*?\\\)", " ", text)
    # Remove markdown formatting
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    text = re.sub(r"!\[.*?\]\(.*?\)", " ", text)  # images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links
    text = re.sub(r"[#*_`~>|]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_math_blocks(text: str) -> list[str]:
    """Extract all LaTeX math blocks from markdown."""
    blocks = []
    # Display math: $$...$$ or \[...\]
    blocks.extend(re.findall(r"\$\$(.*?)\$\$", text, re.DOTALL))
    blocks.extend(re.findall(r"\\\[(.*?)\\\]", text, re.DOTALL))
    # Inline math: $...$  or \(...\)
    blocks.extend(re.findall(r"(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)", text))
    blocks.extend(re.findall(r"\\\((.*?)\\\)", text))
    return [b.strip() for b in blocks if b.strip()]


def normalized_edit_distance(s1: str, s2: str) -> float:
    """Compute normalized Levenshtein distance between two strings.

    Returns a value in [0, 1] where 0 = identical, 1 = completely different.
    Uses word-level tokens for efficiency on long documents.
    """
    words1 = s1.split()
    words2 = s2.split()

    if not words1 and not words2:
        return 0.0
    if not words1 or not words2:
        return 1.0

    # Word-level Levenshtein via dynamic programming
    # Use two-row optimization for memory efficiency
    m, n = len(words1), len(words2)
    prev = list(range(n + 1))
    curr = [0] * (n + 1)

    for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if words1[i - 1] == words2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev, curr = curr, prev

    distance = prev[n]
    return distance / max(m, n)


def compute_metrics(ground_truth: str, candidate: str) -> dict:
    """Compute quality metrics comparing candidate to ground truth."""
    # Text similarity
    gt_plain = strip_formatting(ground_truth)
    cand_plain = strip_formatting(candidate)
    text_distance = normalized_edit_distance(gt_plain, cand_plain)
    text_similarity = 1.0 - text_distance

    # Equation fidelity
    gt_math = extract_math_blocks(ground_truth)
    cand_math = extract_math_blocks(candidate)

    math_count_gt = len(gt_math)
    math_count_cand = len(cand_math)

    # Simple equation content similarity: average best-match similarity
    # for each ground truth equation
    if gt_math:
        eq_similarities = []
        for gt_eq in gt_math:
            if cand_math:
                best = max(
                    1.0 - normalized_edit_distance(gt_eq, c_eq)
                    for c_eq in cand_math
                )
            else:
                best = 0.0
            eq_similarities.append(best)
        equation_similarity = sum(eq_similarities) / len(eq_similarities)
    else:
        equation_similarity = 1.0 if not cand_math else 0.5

    # Overall score (equal weight)
    overall = (text_similarity + equation_similarity) / 2

    return {
        "text_similarity": round(text_similarity, 4),
        "equation_similarity": round(equation_similarity, 4),
        "overall_score": round(overall, 4),
        "math_blocks_ground_truth": math_count_gt,
        "math_blocks_candidate": math_count_cand,
        "text_words_ground_truth": len(gt_plain.split()),
        "text_words_candidate": len(cand_plain.split()),
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def run_paper(paper: dict, converters: list[str]) -> dict:
    """Run benchmark for a single paper. Returns metrics dict."""
    arxiv_id = paper["id"]
    print(f"\n{'='*60}")
    print(f"Paper: {paper.get('title', arxiv_id)}")
    print(f"arXiv: {arxiv_id}")
    print(f"{'='*60}")

    paper_dir = RESULTS_DIR / arxiv_id
    paper_dir.mkdir(parents=True, exist_ok=True)

    # Download
    work_dir = paper_dir / "_work"
    work_dir.mkdir(exist_ok=True)

    pdf_path = work_dir / f"{arxiv_id}.pdf"
    source_dir = work_dir / "source"

    if not pdf_path.exists() or not source_dir.exists():
        print("\n[1/4] Downloading from arXiv...")
        pdf_path, source_dir = download_arxiv(arxiv_id, work_dir)
    else:
        print("\n[1/4] Using cached download")

    # Ground truth
    gt_path = paper_dir / "ground-truth.md"
    if not gt_path.exists():
        print("\n[2/4] Converting LaTeX → markdown (ground truth)...")
        tex_file = find_main_tex(source_dir)
        if tex_file is None:
            print("  ERROR: No .tex file found!", file=sys.stderr)
            return {"error": "no_tex_file"}
        convert_latex_to_markdown(tex_file, source_dir, gt_path)
    else:
        print("\n[2/4] Using cached ground truth")

    if not gt_path.exists():
        print("  ERROR: Ground truth conversion failed!", file=sys.stderr)
        return {"error": "ground_truth_failed"}

    gt_text = gt_path.read_text(encoding="utf-8")
    results = {"arxiv_id": arxiv_id, "title": paper.get("title", ""), "converters": {}}

    # Run each converter
    step = 3
    for name in converters:
        out_path = paper_dir / f"{name}.md"
        print(f"\n[{step}/4] Converting PDF → markdown ({name})...")

        try:
            if name == "marker":
                elapsed = convert_with_marker(pdf_path, out_path)
            elif name == "mineru":
                elapsed = convert_with_mineru(pdf_path, out_path)
            else:
                print(f"  Unknown converter: {name}", file=sys.stderr)
                continue
        except Exception as e:
            print(f"  ERROR: {e}", file=sys.stderr)
            results["converters"][name] = {"error": str(e)}
            step += 1
            continue

        if out_path.exists():
            cand_text = out_path.read_text(encoding="utf-8")
            metrics = compute_metrics(gt_text, cand_text)
            metrics["elapsed_seconds"] = round(elapsed, 2)
            results["converters"][name] = metrics
            print(f"  Time: {elapsed:.1f}s | Text: {metrics['text_similarity']:.3f} | "
                  f"Equations: {metrics['equation_similarity']:.3f} | "
                  f"Overall: {metrics['overall_score']:.3f}")
        else:
            results["converters"][name] = {"error": "no_output"}

        step += 1

    # Save per-paper metrics
    metrics_path = paper_dir / "metrics.json"
    metrics_path.write_text(json.dumps(results, indent=2))

    return results


def print_summary(all_results: list[dict], converters: list[str]) -> None:
    """Print a summary table to stdout."""
    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")

    # Header
    header = f"{'Paper':<30}"
    for name in converters:
        header += f" | {name:>12} txt  eq  time"
    print(header)
    print("-" * len(header))

    for r in all_results:
        if "error" in r:
            continue
        label = r["arxiv_id"][:28]
        row = f"{label:<30}"
        for name in converters:
            if name in r["converters"] and "error" not in r["converters"][name]:
                m = r["converters"][name]
                row += f" | {name:>12} {m['text_similarity']:.2f} {m['equation_similarity']:.2f} {m['elapsed_seconds']:5.1f}s"
            else:
                row += f" | {name:>12}  --   --     --"
        print(row)


def main():
    parser = argparse.ArgumentParser(description="Benchmark PDF-to-markdown converters")
    parser.add_argument("--paper", type=str, help="Run only this arXiv ID")
    parser.add_argument(
        "--converters", type=str, default="marker,mineru",
        help="Comma-separated list of converters to test (default: marker,mineru)"
    )
    args = parser.parse_args()

    converters = [c.strip() for c in args.converters.split(",")]

    # Load paper list
    with open(PAPERS_FILE, "rb") as f:
        config = tomllib.load(f)

    papers = config["papers"]
    if args.paper:
        papers = [p for p in papers if p["id"] == args.paper]
        if not papers:
            print(f"Paper {args.paper} not found in {PAPERS_FILE}", file=sys.stderr)
            sys.exit(1)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    all_results = []
    for paper in papers:
        result = run_paper(paper, converters)
        all_results.append(result)

    # Save summary
    summary_path = RESULTS_DIR / "summary.json"
    summary_path.write_text(json.dumps(all_results, indent=2))

    print_summary(all_results, converters)
    print(f"\nResults saved to {RESULTS_DIR}/")


if __name__ == "__main__":
    main()
