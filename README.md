# Bengaluru's Vanishing Lakes: Mapping the Link Between Water Body Loss and Groundwater Stress

An end-to-end data analysis project investigating the relationship between Bengaluru's historical lake/water body loss and present-day groundwater stress, using government survey data, crowd-sourced infrastructure data, and official scientific assessments.

**[Interactive Power BI Dashboard](powerbi/bengaluru_water_crisis_dashboard.pdf)** · **[Dashboard Screenshots](powerbi/screenshots/)**

---

## The Question

Bengaluru is facing a well-documented groundwater crisis. This project asks: **does historical lake loss actually predict where groundwater stress is worst today** — and can a simple, publicly available proxy (borewell density) reliably identify the wards facing the greatest risk?

## Key Findings

- **1,521 water bodies** existed historically across Bengaluru Metropolitan Area (BMA); **824 (54%) are now disused**, though this accounts for only ~11% of total historical water-body *area* — smaller lakes vanish far more often than large ones.
- **Kasaba hobli is the most severe case**: 85.7% of its water bodies are disused, accounting for **463 acres lost across 23 named lakes** — now roads, housing, and a BMTC bus terminal, among other conversions.
- Citywide, disused water bodies were most often converted into **buildings/housing (540 acres)** and **roads (375 acres)** — together over 900 acres of historical lake area.
- **Disused percentage correlates strongly with acreage lost** (Pearson r = 0.77, p = 0.002, n=13 hoblis), and this relationship **strengthens** after controlling for hobli size (partial r = 0.81, p = 0.001) — ruling out the obvious confound that bigger hoblis simply have more of everything.
- **Borewell density is a statistically significant, though imperfect, predictor of official groundwater-critical status.** Wards in the top third by borewell density are **47.5% likely to be on BWSSB/IISc's official critical-wards list**, versus a 32.9% citywide baseline (binomial test, p = 0.0047).

## Data Sources

| Dataset | Source | Description |
|---|---|---|
| Water body inventory | [EMPRI-CLC, 2018](https://data.opencity.in/dataset/inventory-of-lakes-bengaluru-metropolitan-area) | Government survey of 1,521 water bodies across BMA; 480-page PDF report |
| Borewell locations | [OpenCity Bengaluru](https://data.opencity.in/dataset/borewells-in-bengaluru) | 7,438 geotagged borewell points (KML) |
| BBMP ward boundaries | [DataMeet](https://github.com/datameet/Municipal_Spatial_Data) | 243 ward polygons, 2022 delimitation (GeoJSON) |
| Groundwater-critical wards | [IISc/BWSSB, 2025](https://data.opencity.in/dataset/groundwater-outlook-of-bengaluru-city-april-2025) | Official list of 80 wards flagged as groundwater-critical |

Note: the raw 480-page water-body inventory PDF (59MB) is excluded from this repo for size reasons — see link above to download it directly.

## Methodology

**1. Extraction (Python + pdfplumber)**
The core lake dataset existed only as tables embedded in a 480-page government PDF. Built custom extraction scripts to parse multi-column tables with merged cells and rotated (vertical) header text, handling row continuations split across page breaks.

**2. Database (SQLite)**
Cleaned data loaded into a relational schema (`sql/schema.sql`) with typed columns and documented relationships between water-body records, disused-lake details, and ward-level borewell counts.

**3. Geospatial analysis (GeoPandas)**
Performed point-in-polygon spatial joins to map 7,438 raw borewell coordinates and 80 critical-ward coordinates onto current BBMP ward boundaries — necessary because ward numbering changed between the 2025 groundwater report and the current 243-ward system (verified and corrected using coordinates rather than trusting ward IDs, which had silently shifted).

**4. Statistical validation (SciPy)**
- Pearson correlation with a partial-correlation confound check (controlling for hobli size)
- Binomial significance test validating borewell density as a predictor of official critical-ward status

**5. Visualization (Python + Power BI)**
Choropleth maps and comparative charts built in Python (matplotlib/geopandas) for exploratory analysis, then rebuilt as an interactive 4-page Power BI dashboard for the final deliverable.

## Repository Structure

```
├── data/
│   ├── raw/              Original source files (GeoJSON, KML, PDF)
│   └── processed/        Cleaned, analysis-ready CSVs
├── notebooks/             Extraction, cleaning, analysis, and stats scripts
├── sql/schema.sql          Database schema
├── bengaluru_water.db      SQLite database
├── outputs/                Python-generated charts/maps
└── powerbi/                 Dashboard (.pbix), PDF export, and screenshots
```

## Key Limitation

Lake data is organized by **hobli** (a state revenue-department subdivision, ~16 units), while borewell and critical-ward data are organized by **BBMP ward** (a municipal subdivision, 243 units). These boundaries don't map cleanly onto each other, so this analysis presents them as complementary layers rather than forcing an unreliable join. A GPS-tagged lake dataset (e.g., CSEI's Bengaluru Lakes Masterlist) would resolve this and enable a direct ward-level correlation between lake loss and groundwater stress — a natural next step for this project.

## Tech Stack

Python (pandas, geopandas, pdfplumber, scipy, matplotlib) · SQLite · Power BI Desktop

## Reproducing This Analysis

```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas geopandas pdfplumber scipy matplotlib

# Run extraction and analysis scripts in order:
python3 notebooks/extract_table_4_3.py
python3 notebooks/extract_table_4_7.py
python3 notebooks/fix_hobli_names.py
python3 notebooks/lake_loss_summary.py
python3 notebooks/build_database.py
python3 notebooks/spatial_join_borewells.py
python3 notebooks/fix_ward_zeros.py
python3 notebooks/extract_critical_wards.py
python3 notebooks/join_critical_wards.py
python3 notebooks/validate_overlap.py
python3 notebooks/stats_test.py
python3 notebooks/test_overlap_significance.py
```

---

*Author: Rahul Patilkulkarni*
