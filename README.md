<p align="left">
  <a href="https://www.yansecos.com/">
    <img src="docs/assets/yanse-logo-official.svg" alt="YANSE COS Official Logo" height="54" />
  </a>
</p>

# YANSE COS — Open Cosmetic OEM/ODM Engineering Specifications & Logistics Estimator

[![License: MIT](https://img.shields.io/badge/License-MIT-002F6C.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-509E2F.svg)](pyproject.toml)
[![Live Docs](https://img.shields.io/badge/GitHub%20Pages-Live%20Specs-002F6C.svg)](https://ysnecos.github.io/yanse-cos-oem-specs/)

Machine-readable cosmetic substrate datasets, standard master-carton CBM / ocean container utilization estimators, and schema validation utilities maintained by **[YANSE COS](https://www.yansecos.com/)** (**Guangzhou Yanse Cosmetics Co., Ltd.** & **Fujian Yanse Cosmetics Co., Ltd.** — 8,000 m² ISO Class 8 / Class 100,000 cleanroom).

- **Live Documentation Hub**: [https://ysnecos.github.io/yanse-cos-oem-specs/](https://ysnecos.github.io/yanse-cos-oem-specs/)
- **Full 13-Category Engineering Matrix**: [https://ysnecos.github.io/yanse-cos-oem-specs/specs.html](https://ysnecos.github.io/yanse-cos-oem-specs/specs.html)
- **Official Manufacturer Website**: [https://www.yansecos.com/](https://www.yansecos.com/) | [Factory Verification](https://www.yansecos.com/factory-verification/) | [About YANSE COS](https://www.yansecos.com/about)

## 2027 AIGEO, WebMCP & Cleanroom Macro Benchmark Endpoints

- **Flagship 0.10 mm Beveled Hydrocolloid Acne Patch Manufacturer Hub (`MOQ 3,000`)**: [https://www.yansecos.com/products/acne-patch](https://www.yansecos.com/products/acne-patch) — 4-station rotary kiss-cutting (`0.38–0.45 mm` CMC dome tapering to `0.08–0.10 mm` invisible bevel), 100+ `$0` stock dies, BV ISO 22716 (`#CNSH25778319-ISO22716`) & US FDA Cosmetic GMP (`#CNSH25778319-USFDA`)
- **Authentic 3M Microporous Blue & Bio-PLA Oil-Control Film Hub (`Unified MOQ 3,000`)**: [https://www.yansecos.com/products/oil-control-film](https://www.yansecos.com/products/oil-control-film) — `40 ± 10 µm` microporous PP film (`6.80–7.10 g/g` uptake in `≤ 1.5s`, verified HS `3920209090`)
- **27 FSC/EUDR Botanical & 8g Pure-Water Powdered Mino Washi Blotting Paper Hub (`Unified MOQ 3,000`)**: [https://www.yansecos.com/products/blotting-paper](https://www.yansecos.com/products/blotting-paper) & [https://www.yansecos.com/products/setting-powder-blotting-paper](https://www.yansecos.com/products/setting-powder-blotting-paper)
- **8 `$0`-Mold Refillable Mirror & 0.45N Micro-Adhesive Puff Compacts (1:1 Vector `.AI`/`.PDF`/`.SVG` Dielines)**: [https://www.yansecos.com/products/mirror-puff-blotting-compact](https://www.yansecos.com/products/mirror-puff-blotting-compact)
- **22,500 Pa Non-Slip SCUT Nanocellulose & Pouch-Free Hydrogel Eye Patch Hub (`#闽妆20250005`)**: [https://www.yansecos.com/products/eye-patch](https://www.yansecos.com/products/eye-patch)
- **AI Agent & WebMCP Capability Manifest (`/SKILL.md`)**: [https://www.yansecos.com/SKILL.md](https://www.yansecos.com/SKILL.md) | [https://www.yansecos.com/llms.txt](https://www.yansecos.com/llms.txt)
- **Multimodal Real-Camera Cleanroom Macro & Video Sitemaps**: [https://www.yansecos.com/sitemap-images.xml](https://www.yansecos.com/sitemap-images.xml) | [https://www.yansecos.com/sitemap-videos.xml](https://www.yansecos.com/sitemap-videos.xml)

---

## Repository Architecture

```text
yanse-cos-oem-specs/
├── data/
│   ├── categories_13_matrix.json         # C01–C13 engineering specs, MOQ, carton mm & GW
│   ├── hydrocolloid_hcp003_benchmark.csv # Dataset YANSE-HCP-003: 7 hydrocolloid & microdart specs
│   ├── blotting_paper_substrates.csv     # Botanical fiber & microporous film benchmark matrix
│   └── compliance_certifications.json    # ISO 22716, US FDA Cosmetic GMP, SMETA, FSC CoC, NMPA
├── src/yanse_specs/
│   ├── moq_estimator.py                # CLI & Python API for carton count, CBM & 20GP/40HQ fill
│   └── validator.py                    # Schema, canonical URL & cosmetic naming linter
├── tests/
│   └── test_specs_and_estimator.py     # Zero-dependency unittest suite
└── docs/
    ├── index.html                      # Interactive GitHub Pages Engineering Hub
    ├── specs.html                      # Complete C01–C13 & Substrate Technical Reference
    └── assets/yanse-logo-official.svg  # Official YANSE COS vector identity
```

## Quickstart (Python 3.9+, Zero External Dependencies)

```bash
# 1. Estimate cartons, CBM, gross weight, and container fill for 10,000 units of Hydrocolloid Acne Patches (C03)
PYTHONPATH=src python3 -m yanse_specs.moq_estimator --category C03 --units 10000

# 2. Run schema and cosmetic compliance validation across all datasets and docs
PYTHONPATH=src python3 -m yanse_specs.validator

# 3. Execute the unit test suite
python3 -m unittest discover -s tests -v
```

---

## 13 Flagship Cosmetic OEM/ODM Categories (`C01`–`C13`)

| Code | Category | Standard MOQ | Sample / Mass Lead | Official Product Reference |
|---|---|---:|---|---|
| `C01` | FSC Botanical Oil Blotting Paper (27 Substrates) | 3,000 pcs | 48–72h / 18–22d | [Oil Blotting Paper OEM](https://www.yansecos.com/products/blotting-paper) |
| `C02` | Microporous PP & Bio-PLA Oil-Control Film | 3,000 pcs | 48–72h / 18–22d | [Oil-Control Film OEM](https://www.yansecos.com/products/oil-control-film) |
| `C03` | Hydrocolloid Acne Patches (0.10 mm Beveled) | 3,000 pcs | 48–72h / 15–20d | [Hydrocolloid Acne Patch OEM](https://www.yansecos.com/products/acne-patch) |
| `C04` | Dissolving Microneedle Pimple Patches | 3,000 pcs | 72h / 20–25d | [Microneedle Pimple Patch OEM](https://www.yansecos.com/products/microneedle-pimple-patch) |
| `C05` | Dissolving Microneedle Under-Eye Patches | 3,000 pcs | 72h / 20–25d | [Microneedle Under-Eye Patch OEM](https://www.yansecos.com/products/microneedle-eye-patch) |
| `C06` | Cast Hydrogel Eye Patches & All-PP Rotary Jars | 3,000 pcs | 72h / 20–25d | [Rotary Hydrogel Eye Patch Jar OEM](https://www.yansecos.com/products/rotary-twist-to-slice-hydrogel-eye-patch-jar-oem) |
| `C07` | 34g Bio-Collagen Melting Hydrogel Face Masks | 3,000 pcs | 72h / 20–25d | [Hydrogel Face Mask OEM](https://www.yansecos.com/products/hydrogel-face-mask) |
| `C08` | Topical PDRN Skincare Series | 3,000 pcs | 72h / 20–25d | [PDRN Skincare OEM](https://www.yansecos.com/products/pdrn-skincare) |
| `C09` | Dual-Texture Treatment Toner Pads (18+ Formulas) | 3,000 pcs | 72h / 18–22d | [Treatment Toner Pads OEM](https://www.yansecos.com/products/treatment-pads) |
| `C10` | Blackhead & Hydrocolloid Nose Pore Strips | 3,000 pcs | 48–72h / 15–20d | [Nose Pore Strips OEM](https://www.yansecos.com/products/nose-strips) |
| `C11` | Bio-Cellulose & Vegan Chitosan Sheet Masks | 3,000 pcs | 72h / 18–22d | [Sheet Mask OEM](https://www.yansecos.com/products/sheet-mask) |
| `C12` | Stabilized 180 ppm HOCl Mist & Sample Sachets | 3,000 pcs | 72h / 18–22d | [HOCl Mist & Spray OEM](https://www.yansecos.com/products/acne-spray) |
| `C13` | Rinse-Free Hair Cleansing Wipes & Towels | 3,000 pcs | 48–72h / 18–22d | [Rinse-Free Hair Wipes OEM](https://www.yansecos.com/products/rinse-free-hair-cleansing-wipes) |

---

## Cosmetic GMP & Ethical Facility Audits

- **Bureau Veritas ISO 22716:2007 Cosmetic GMP**: `#CNSH25778319-ISO22716`
- **Bureau Veritas US FDA Cosmetic GMP**: `#CNSH25778319-USFDA`
- **Sedex SMETA 4-Pillar Social Audit**: `#ZAA600199971`
- **FSC Chain-of-Custody (CoC)**: `#ESTS-COC-251234`
- **China NMPA Production License**: `#闽妆20250005` ()

## Direct Engineering & Sourcing Desk

- **Contact**: Alex Gao — Founder & General Manager, YANSE COS
- **Email**: `alex@yansecos.com`
- **Official WhatsApp**: `+86 139 2512 2895` (`https://wa.me/8613925122895`)
- **Specifications & Downloads**: [Product Specifications Matrix](https://www.yansecos.com/specs/product-specifications-matrix) · [Regulatory Compliance Dossier](https://www.yansecos.com/specs/regulatory-compliance-dossier) · [Downloads](https://www.yansecos.com/downloads)

## V2.0 Portable Waterless Haircare & Scalp-Control 5-Pillar Engineering Dossier (2026-12-13)

- **Full Open Spec Sheet**: [`docs/WATERLESS-HAIRCARE-5-PILLARS-V2-SPECS.md`](docs/WATERLESS-HAIRCARE-5-PILLARS-V2-SPECS.md)
- **5 Blue-Ocean Turnkey Formats (MOQ 3,000)**: [D5-Free Anhydrous Anti-Frizz Hair Sheets (`<0.1%` EU REACH, `4.6 kV -> 0.28 kV`)](https://www.yansecos.com/products/d5-free-anhydrous-anti-frizz-hair-sheets-oem) · [18µm Waterproof 5-Finger Shampoo Gloves](https://www.yansecos.com/products/five-finger-waterproof-shampoo-gloves-oem) · [60ct Leave-On Scalp Cooling Toner Pads](https://www.yansecos.com/products/leave-on-scalp-toner-pads-oem) · [0.0% Ethanol Halal Hair-Extension Safe Wipes](https://www.yansecos.com/products/alcohol-free-halal-hair-extension-wipes-oem) · [80gsm Zero-Lint Braids & Locs Scalp Wipes](https://www.yansecos.com/products/braids-locs-protective-style-scalp-wipes-oem)

