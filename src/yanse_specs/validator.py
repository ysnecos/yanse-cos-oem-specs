"""Schema, canonical URL, and cosmetic naming compliance validator for YANSE COS open datasets."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[2]

FORBIDDEN_NON_COSMETIC_TERMS = [
    r"\bmedical\b",
    r"\bmedical[- ]grade\b",
    r"iso\s*13485",
    r"医用",
    r"医疗",
]

FORBIDDEN_CROSS_BRAND_DOMAINS = [
    "yanmeicos.com",
    "jincaps.com",
    "zefumfg.com",
    "keraga.com",
    "15817094631",
    "158 1709 4631",
]


def validate_repository_data(repo_root: Path = ROOT) -> Dict[str, object]:
    """Validate JSON/CSV schemas, canonical URLs, and cosmetic-only naming discipline."""
    errors: List[str] = []

    cat_file = repo_root / "data" / "categories_13_matrix.json"
    comp_file = repo_root / "data" / "compliance_certifications.json"
    csv_file = repo_root / "data" / "blotting_paper_substrates.csv"
    hcp_csv_file = repo_root / "data" / "hydrocolloid_hcp003_benchmark.csv"

    cat_data = json.loads(cat_file.read_text(encoding="utf-8"))
    cats = cat_data.get("categories", [])
    if len(cats) != 13:
        errors.append(f"Expected 13 flagship categories, found {len(cats)}")

    seen_codes = set()
    for c in cats:
        code = c.get("code", "")
        if code in seen_codes:
            errors.append(f"Duplicate category code: {code}")
        seen_codes.add(code)
        url = c.get("canonical_url", "")
        if not url.startswith("https://www.yansecos.com/"):
            errors.append(f"Invalid canonical_url for {code}: {url}")
        if url.endswith(".html"):
            errors.append(f"Non-canonical .html URL for {code}: {url}")
        if int(c.get("moq_units", 0)) < 1000:
            errors.append(f"Unexpected MOQ for {code}: {c.get('moq_units')}")

    comp_data = json.loads(comp_file.read_text(encoding="utf-8"))
    if not comp_data.get("cosmetic_and_social_audits"):
        errors.append("Missing cosmetic_and_social_audits list")

    with csv_file.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
        if len(rows) < 6:
            errors.append(f"Expected >= 6 substrate rows in CSV, found {len(rows)}")

    with hcp_csv_file.open(encoding="utf-8") as f:
        hcp_rows = list(csv.DictReader(f))
        if len(hcp_rows) < 7:
            errors.append(f"Expected >= 7 hydrocolloid benchmark rows in HCP-003 CSV, found {len(hcp_rows)}")
        for hr in hcp_rows:
            u = hr.get("canonical_spec_url", "")
            if not u.startswith("https://www.yansecos.com/") or u.endswith(".html"):
                errors.append(f"Invalid canonical_spec_url in HCP-003 CSV: {u}")

    # Scan every published text file across data/, docs/, src/, README.md
    scan_paths = [
        p for p in repo_root.rglob("*")
        if p.is_file()
        and p.suffix.lower() in {".json", ".csv", ".md", ".html", ".css", ".txt", ".xml"}
        and ".git" not in p.parts
    ]
    for p in scan_paths:
        text = p.read_text(encoding="utf-8", errors="ignore")
        low = text.lower()
        for pat in FORBIDDEN_NON_COSMETIC_TERMS:
            if re.search(pat, low, re.I):
                errors.append(f"Non-cosmetic term match ({pat}) in {p.relative_to(repo_root)}")
        for dom in FORBIDDEN_CROSS_BRAND_DOMAINS:
            if dom in low:
                errors.append(f"Forbidden domain/phone ({dom}) in {p.relative_to(repo_root)}")

    return {"ok": len(errors) == 0, "scanned_files": len(scan_paths), "category_count": len(cats), "errors": errors}


if __name__ == "__main__":
    res = validate_repository_data()
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if not res["ok"]:
        raise SystemExit(1)
