"""Open-source MOQ carton, CBM, and ocean container utilization estimator for YANSE COS categories."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any, Dict, List

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "categories_13_matrix.json"

CONTAINER_USABLE_CBM = {
    "20GP": 28.0,
    "40GP": 58.0,
    "40HQ": 68.0,
}


def load_categories(path: Path = DATA_PATH) -> List[Dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload["categories"]


def estimate_shipment(category_code: str, order_units: int, path: Path = DATA_PATH) -> Dict[str, Any]:
    """Calculate master cartons, total CBM, gross weight, and container fill ratios."""
    code = category_code.strip().upper()
    cats = {c["code"]: c for c in load_categories(path)}
    if code not in cats:
        raise ValueError(f"Unknown category code {code!r}. Expected one of: {', '.join(sorted(cats))}")
    if order_units <= 0:
        raise ValueError("order_units must be a positive integer")

    cat = cats[code]
    moq = int(cat["moq_units"])
    units_per_ctn = int(cat["units_per_master_carton"])
    l_mm, w_mm, h_mm = cat["master_carton_mm"]
    ctn_cbm = (l_mm * w_mm * h_mm) / 1_000_000_000.0
    master_cartons = math.ceil(order_units / units_per_ctn)
    total_cbm = round(master_cartons * ctn_cbm, 3)
    total_gw_kg = round(master_cartons * float(cat["master_carton_gw_kg"]), 2)

    return {
        "category_code": code,
        "category_name": cat["name"],
        "canonical_url": cat["canonical_url"],
        "order_units": order_units,
        "meets_standard_moq": order_units >= moq,
        "standard_moq_units": moq,
        "units_per_master_carton": units_per_ctn,
        "master_cartons": master_cartons,
        "single_carton_cbm": round(ctn_cbm, 4),
        "total_cbm": total_cbm,
        "total_gross_weight_kg": total_gw_kg,
        "fill_ratio_20gp_pct": round((total_cbm / CONTAINER_USABLE_CBM["20GP"]) * 100, 1),
        "fill_ratio_40hq_pct": round((total_cbm / CONTAINER_USABLE_CBM["40HQ"]) * 100, 1),
        "sample_lead_hours": cat["sample_lead_hours"],
        "mass_lead_days": cat["mass_lead_days"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="YANSE COS OEM/ODM Carton & CBM Estimator")
    parser.add_argument("--category", required=True, help="Category code (C01..C13)")
    parser.add_argument("--units", type=int, default=3000, help="Order quantity in retail units (default: 3000)")
    args = parser.parse_args()
    result = estimate_shipment(args.category, args.units)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
