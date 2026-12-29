"""Verify the frozen 29 December 2026 MTT editions in this Git checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify():
    catalogue = json.loads((ROOT / "manifest.json").read_bytes())
    folders = catalogue["editions"]
    assert len(folders) == 43
    assert {p.name for p in ROOT.iterdir() if p.is_dir() and p.name.isdigit()} == set(folders)
    concepts, ids, pdfs = set(), set(), set()
    pages = references = count = 0
    for folder, hashes in folders.items():
        assert folder.isdigit() and len(folder) == 3
        base = ROOT / folder
        assert {p.name: digest(p) for p in base.iterdir()} == hashes, folder
        assert {"main.pdf", "main.tex", "paper.md", "edition.json"} <= hashes.keys()
        data = json.loads((base / "edition.json").read_bytes())
        assert data["number"] == int(folder) and data["version"]
        assert data["pdf_sha256"] == hashes["main.pdf"]
        assert data["markdown_sha256"] == hashes["paper.md"]
        assert data["source_sha256"]["main.tex"] == hashes["main.tex"]
        assert all(hashes[k] == v for k, v in data["source_sha256"].items())
        assert data["concept_doi"].startswith("10.5281/zenodo.")
        assert data["previous"] != data["concept_doi"]
        concepts.add(data["concept_doi"])
        pdfs.add(data["pdf_sha256"])
        ids.add(data["id"])
        pages += data["pages"]
        assert len(set(data["references"])) == len(data["references"]) > 0
        references += len(data["references"])
        count += len(hashes)
    assert len(concepts) == len(ids) == len(pdfs) == 43
    assert (pages, references) == (816, 808)
    checks = ROOT / "checks"
    assert {p.name: digest(p) for p in checks.iterdir() if p.is_file()} == catalogue["checks"]
    assert set(catalogue["checks"]) == {"README.md", "cycle.py", "motion.py", "heat.py", "returns.py"}
    print(f"{len(folders)} editions | {count} files | {pages} pages | {references} references | 4 arithmetic scripts", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions for the checks")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--arithmetic", action="store_true", help="also run the finite tests (requires SymPy)")
    args = cli.parse_args()
    verify()
    if args.arithmetic:
        for name in ("heat", "returns", "motion", "cycle"):
            subprocess.run([sys.executable, "-B", name + ".py"], cwd=ROOT / "checks", check=True)
