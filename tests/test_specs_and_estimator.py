"""Unit tests for YANSE COS open specification datasets and carton CBM estimator."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from yanse_specs.moq_estimator import estimate_shipment, load_categories
from yanse_specs.validator import validate_repository_data


class TestYanseSpecs(unittest.TestCase):
    def test_13_categories_loaded(self) -> None:
        cats = load_categories()
        self.assertEqual(len(cats), 13)
        codes = [c["code"] for c in cats]
        self.assertEqual(codes, [f"C{i:02d}" for i in range(1, 14)])

    def test_blotting_paper_cbm_estimation(self) -> None:
        res = estimate_shipment("C01", 3000)
        self.assertTrue(res["meets_standard_moq"])
        self.assertEqual(res["master_cartons"], 13)
        self.assertGreater(res["total_cbm"], 0.4)
        self.assertLess(res["total_cbm"], 0.6)

    def test_hydrocolloid_acne_patch_moq_flag(self) -> None:
        res = estimate_shipment("C03", 1000)
        self.assertFalse(res["meets_standard_moq"])
        self.assertEqual(res["category_name"], "Hydrocolloid Acne Patches")

    def test_invalid_category_raises(self) -> None:
        with self.assertRaises(ValueError):
            estimate_shipment("C99", 3000)

    def test_repository_compliance_and_schema(self) -> None:
        report = validate_repository_data(ROOT)
        self.assertTrue(report["ok"], msg=f"Validation errors: {report['errors']}")


if __name__ == "__main__":
    unittest.main()
