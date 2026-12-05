# Pre-Conversion Georeferencing Diagnostics for BIM-to-GIS Integration

### *A Reproducible Open-Source Approach to Validating IFC 4 LoGeoRef (10–50) Readiness and Cross-Level Alignment for CityGML 3.0 and 3DCityDB v5*

[![Standard: IFC 4](https://img.shields.io/badge/BIM_Standard-IFC_4_(ISO_16739--1)-005A9C?style=flat-square)](https://technical.buildingsmart.org/standards/ifc/)
[![Validation: IDS 1.0](https://img.shields.io/badge/Validation-buildingSMART_IDS_1.0-1F7A8C?style=flat-square)](https://standards.buildingsmart.org/IDS/)
[![Target: CityGML 3.0](https://img.shields.io/badge/GIS_Target-OGC_CityGML_3.0-2E7D32?style=flat-square)](https://www.ogc.org/standard/citygml/)
[![Database: 3DCityDB v5](https://img.shields.io/badge/3D_DB-3DCityDB_v5_(PostGIS)-336791?style=flat-square)](https://www.3dcitydb.org/)
[![Open Source: 100%](https://img.shields.io/badge/Stack-100%25_Open_Source-4CAF50?style=flat-square)](#-open-source-technology-stack)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

> **Program:** Master of Qualification and Specialization in Building Information Modeling and Management (BIMM) — *Syrian Virtual University*  
> **Author:** Abdulla F. Ebrahim (`abdulla_366117`)  
> **Supervisors:** Dr. Ali Ismail & Dr. Sonia Ahmed  
> **Research Paradigm:** Design Science Research (DSR) · Zero Proprietary Middleware

---


## Abstract & Research Motivation

Integrating **Building Information Modeling (BIM)** and **Geographic Information Systems (GIS)** is foundational to 3D urban modeling, City Information Modeling (CIM), and Urban Digital Twins (UDTs). Yet the two domains operate on fundamentally different spatial reference models, coordinate conventions, and data structures. In practice, **IFC 4 (`ISO 16739-1:2018`)** exports frequently exhibit incomplete georeferencing, mixed **Level of Georeferencing (`LoGeoRef 10–50`)** metadata, and silent contradictions across coexisting spatial definitions—such as discrepancies between civic addresses or WGS84 geographic coordinates (`IfcSite`), local placement hierarchies (`IfcLocalPlacement`), project coordinate contexts (`WorldCoordinateSystem` / `TrueNorth`), and projected map conversion parameters (`IfcMapConversion` / `IfcProjectedCRS`).

### Empirical Gap Motivating This Study
Recent systematic reviews and conversion benchmarks expose four recurring failure points in automated BIM-to-GIS workflows:
* **Widespread Interoperability & Validation Deficits:** Across 314 CIM and BIM–GIS studies reviewed by *Alashi & Ertekin (2026)*, interoperability barriers appear in **85.4%** of publications alongside persistent gaps in data quality (**67.8%**), validation (**32.5%**), standardization (**28.0%**), and replicability (**27.1%**)—with **51.3%** achieving only medium replicability due to under-documented toolchains.
* **Redundant & Non-Reconciled IFC Georeferencing:** Under *Clemen & Görne's (2019)* "pessimistic assumption," IFC 4 distributes spatial reference parameters independently across Levels 10–50; higher levels do **not** automatically overwrite or reconcile lower-level attributes, enabling silent cross-level conflicts (e.g., double-offset shifts or conflicting True North rotations).
* **Schema-Valid Yet Spatially Corrupted Outputs:** As demonstrated by *Kim (2026)* on a 23,861-product IFC-to-CityGML 3.0 conversion (where 728 elements were silently omitted despite passing schema validation), syntactic schema checks alone cannot guarantee geometric integrity or positional accuracy.
* **Architectural Boundaries of IDS 1.0:** While buildingSMART's **IDS 1.0** standard (*June 2024*) enables transparent, "white-box" declarative compliance checking, empirical evaluations (*Bigai & Santos, 2024; Cerovšek & Omar, 2025; Fischer et al., 2025*) confirm that IDS 1.0 excludes geometric math, unit-aware scaling, multi-hop entity traversal, and cross-entity coordinate consistency checks.

To resolve these gaps without commercial ETL middleware (e.g., FME or ArcGIS Pro), this repository implements a **reproducible, two-tier pre-conversion georeferencing diagnostic gate** coupling **buildingSMART IDS 1.0 (`IfcTester`)** with **procedural Python (`IfcOpenShell`)**, validated end-to-end against **OGC CityGML 3.0**, **3DCityDB v5 (Docker/PostGIS)**, and **QGIS**.

---

## Core Research Objectives

1. **Baseline & Failure Mode Audit:** Characterize how missing, partial, or conflicting georeferencing definitions in **IFC 4** models behave across `LoGeoRef (10–50)` levels and downstream **CityGML 3.0 / 3DCityDB v5** ingestion.
2. **Two-Tier Readiness & Alignment Gate:** Couple declarative **IDS 1.0 (`IfcTester`)** rules with procedural **Python (`IfcOpenShell`)** diagnostics to distinguish *present* vs. *valid* `LoGeoRef (10–50)` levels, classify the highest valid level, and detect cross-level contradictions before conversion.
3. **Open-Source Downstream GIS Testbed:** Execute reproducible **IFC 4 → OGC CityGML 3.0** schema transformation and containerized **3DCityDB v5 (PostgreSQL/PostGIS)** ingestion across four controlled test profiles to measure spatial placement outcomes in **QGIS**.
4. **Deterministic Reporting & Quantitative Benchmarking:** Generate repeatable `JSON` and `Markdown` audit artifacts evaluated against seven explicit quantitative and operational Key Performance Indicators (KPIs).

---

## End-to-End Architecture & Workflow

Following a **Design Science Research (DSR)** methodology, the framework operates as a deterministic four-stage open-source pipeline that intercepts georeferencing defects upstream before schema transformation:



| Stage | Pipeline Module | Technical Operations | Open-Source Tooling | Artifact / Gate Output |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **BIM Inspection & Test Prep** | Inspect multi-story IFC 4 geometry and author 4 controlled georeferencing profiles (**Missing**, **Partial**, **Aligned**, **Conflicting**). | Bonsai (BlenderBIM), FZKViewer | Controlled IFC 4 dataset (`05_sample_data/`) |
| **2A** | **Diagnostic Gate · Tier 1** *(Declarative Schema)* | Execute modular XML rules (`LGR-10`–`LGR-50B`) checking spatial container/entity presence and `^EPSG:[0-9]{4,5}$` formatting. | buildingSMART IDS 1.0, `IfcTester` | Binary Pass/Fail schema compliance report |
| **2B** | **Diagnostic Gate · Tier 2** *(Procedural Semantics)* | Walk multi-hop STEP chains, normalize model units to meters, compute `TrueNorth` azimuths, verify `SourceCRS` links, and detect cross-level contradictions. | Python 3, `IfcOpenShell` | Highest valid `LoGeoRef (10–50)` verdict, conflict flags, deterministic `JSON` & `Markdown` reports |
| **3** | **Conversion & 3D Persistence** | Transform IFC 4 models into OGC CityGML 3.0 and ingest each test profile into isolated PostgreSQL/PostGIS databases. | TUM `ifc-to-citygml3`, IDIBAU `ifc2citygml`, Docker, 3DCityDB v5 (`citydb-tool`) | Queryable 3D city model tables in 3DCityDB v5 |
| **4** | **GIS Verification & KPI Audit** | Overlay persisted 3D layers on OSM/projected reference grids; run PostGIS queries to quantify $\Delta XY$, $\Delta Z$, $\Delta \theta$, `ST_3DExtent`, and feature retention. | QGIS (LTR), PostGIS | Quantitative KPI benchmark tables & spatial drift evidence |

> **Gate Routing Logic:** Verified models (`Aligned`) proceed directly to **Stage 3** for clean GIS ingestion; models flagged with defects or cross-level conflicts (`Incomplete` / `Contradicting`) are logged as pre-conversion failures and run separately into isolated 3DCityDB v5 instances strictly for controlled comparative benchmarking.

---

## Two-Tier Pre-Conversion Diagnostic Gate

Grounded in *Cerovšek & Omar's (2025)* checkability taxonomy (explicit vs. implicit/analytical compliance), the diagnostic gate strictly separates **declarative schema presence** from **procedural geometric verification**:

### LoGeoRef (10–50) Coverage Matrix: Tier 1 (IDS 1.0) vs. Tier 2 (Python)

| LoGeoRef Level | IFC 4 Mechanism (*Clemen & Görne, 2019*) | Tier 1 · `IDS 1.0` (`01_ids_rules/check_logeo_ref.ids`) | Tier 2 · `Python` (`02_scripts/audit_logeo_ref_semantics.py`) |
| :--- | :--- | :--- | :--- |
| **LoGeoRef 10** | `IfcSite.SiteAddress` → `IfcPostalAddress` | **`LGR-10`:** Requires `IfcSite` to populate `SiteAddress`. | Traverses direct `site.SiteAddress` reference to inspect only the site's civic fields (`Town`, `Region`, `Country`, `PostalCode`). |
| **LoGeoRef 20** | `IfcSite` (`RefLatitude`, `RefLongitude`, `RefElevation`) | **`LGR-20`:** Requires all three geographic attributes on `IfcSite`. | Parses IFC compound DMS tuples into decimal degrees (`WGS84`), scales `RefElevation` to meters, and checks bounds. |
| **LoGeoRef 30** | `IfcSite.ObjectPlacement` → `IfcLocalPlacement` → `Location` | **`LGR-30`:** Requires `ObjectPlacement` on `IfcSite`. | Walks the 4-hop STEP chain, converts raw coordinates via `IfcUnitAssignment` to meters, and verifies root `PlacementRelTo = None`. |
| **LoGeoRef 40** | `IfcGeometricRepresentationContext` (`ContextType='Model'`) → `WorldCoordinateSystem`, `TrueNorth` | **`LGR-40`:** Requires `TrueNorth` on the `'Model'` representation context. | Extracts WCS origin, verifies non-degenerate/unit `TrueNorth` vector, and computes grid-to-true-north azimuth $\theta$ (`yaxis2angle`). |
| **LoGeoRef 50** | `IfcMapConversion` + `IfcProjectedCRS` | **`LGR-50A`:** Requires `IfcMapConversion` (`Eastings`, `Northings`, `OrthogonalHeight`, `TargetCRS`).<br>**`LGR-50B`:** Enforces `^EPSG:[0-9]{4,5}$` regex on `IfcProjectedCRS.Name`. | Verifies `IfcMapConversion.SourceCRS` links back to the primary `'Model'` context; extracts `Scale`, grid rotation (`xaxis2angle`), and CRS datums; executes cross-level contradiction checks. |

> [!IMPORTANT]
> **Documented Empirical Finding (Why Tier 1 Alone Is Insufficient):**  
> During empirical testing (preserved in commit history), adding a direct `IFCPOSTALADDRESS` specification (`LGR-10B`) in IDS 1.0 caused **false-positive failures** on valid georeferenced models. Because IDS 1.0 lacks reference-chain traversal from `IfcSite.SiteAddress`, `IfcTester` evaluated unrelated/empty template addresses (`#31`, `#53827`, `#53828`) attached to `IfcActor`/`IfcOrganization`. Delegating relationship traversal and cross-level math to **Tier 2 Python** eliminates false positives while keeping **Tier 1 IDS 1.0** 100% generic and schema-compliant.

### Tier 2 Cross-Level Contradictions Audited
1. **Double-Offset Shift Risk (`LoGeoRef 30` vs. `LoGeoRef 50`):** Flags when `IfcSite` placement carries large projected coordinates (e.g., $> 10{,}000\text{ m}$ from origin) *simultaneously* with non-zero `IfcMapConversion` `Eastings`/`Northings`—preventing double translation in CityGML 3.0.
2. **Orphaned Coordinate Operation (`LoGeoRef 40` vs. `LoGeoRef 50`):** Flags when `IfcMapConversion.SourceCRS` does not reference the primary top-level `'Model'` `IfcGeometricRepresentationContext`.
3. **Degenerate or Conflicting Orientation (`LoGeoRef 40` vs. `LoGeoRef 50`):** Detects zero-length/non-unit `TrueNorth` vectors and quantifies angular disagreement ($\Delta\theta$) between `TrueNorth` and `IfcMapConversion` (`XAxisAbscissa` / `XAxisOrdinate`).
4. **Geographic vs. Projected CRS Mismatch (`LoGeoRef 20` vs. `LoGeoRef 50`):** Cross-checks `IfcSite` WGS84 coordinates against projected `Eastings`/`Northings` in the declared `EPSG` zone to catch hemisphere, zone, or unit errors.

---

## Controlled Experimental Design (4 Test Profiles)

Adopting positive and negative DSR validation testing (*Bigai & Santos, 2024*), controlled multi-story IFC 4 building test cases are isolated into separate **3DCityDB v5** database instances across four georeferencing profiles:

| Profile ID | Controlled Test Case | Georeferencing Configuration | Expected Pre-Conversion Gate Output | Expected Downstream GIS Outcome (3DCityDB v5 / QGIS) |
| :--- | :--- | :--- | :--- | :--- |
| **Profile A** | **Missing Georeferencing** | Local engineering origin `(0, 0, 0)` only; no `LoGeoRef 20–50` metadata | Fails IDS `LGR-20`–`LGR-50B`; `Highest Valid = None / 10` | Severe positional drift or `(0, 0)` origin fallback in ocean/null island |
| **Profile B** | **Partial Georeferencing** | Populates `LoGeoRef 20` (`RefLat/Lon`) and/or `LoGeoRef 30` without `IfcMapConversion` / `IfcProjectedCRS` | Fails `LGR-50A/B`; `Highest Valid = 20 or 30`; warns missing formal EPSG CRS | Converter-dependent fallback, CRS ambiguity, or missing rotation alignment |
| **Profile C** | **Aligned `LoGeoRef 50` Baseline** | Complete, unit-consistent `LoGeoRef 10–50` with valid `EPSG:XXXX`, linked `SourceCRS`, and local `IfcSite` near origin | Passes all IDS rules (`6/6`) + Tier 2 `ALIGNED`; `Highest Valid = 50` | Exact placement on target footprint (`ΔXY ≈ 0 m`, `ΔZ ≈ 0 m`, valid `ST_3DExtent`) |
| **Profile D** | **Conflicting Cross-Level Georeferencing** | Syntactically passes IDS 1.0, but injects double-offset (`LoGeoRef 30 + 50`), conflicting `TrueNorth` vs. `MapConversion` rotation, or WGS84/UTM mismatch | Passes Tier 1 IDS (`6/6`), **intercepted by Tier 2 as `CONTRADICTING`** with exact offset diagnostics | Demonstrates silent corruption if unconverted/unblocked (systematic planar/vertical shift or rotated footprint) |

---

## Key Performance Indicators (KPIs) & Evaluation Metrics

To evaluate both the **Pre-Conversion Diagnostic Gate** and **Downstream GIS Integration** rigorously, the thesis tracks seven quantitative and operational KPIs across all controlled test runs:

| KPI ID | Category | Key Performance Indicator | Formula / Measurement Method | Unvalidated Baseline | Target / Gate Criterion |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **KPI-1** | Readiness Classification | **Highest Valid `LoGeoRef` Level** | Deterministic tier evaluation (`None`, `10`, `20`, `30`, `40`, `50`) requiring both Tier 1 schema pass and Tier 2 semantic validity. | Unverified; inferred from export dialog | **100% deterministic classification** per model before conversion |
| **KPI-2** | Diagnostic Accuracy | **Cross-Level Contradiction Detection Rate (Recall / False-Positive Rate)** | $\text{Detection Rate} = \frac{TP}{TP + FN}$ across injected conflicts (double-offset, CRS mismatch, azimuth conflict, unlinked `SourceCRS`); zero false positives on aligned models. | `0%` detection (silent conflicts pass through) | **100% detection** of injected conflicts; **0% false-positive rate** on valid models |
| **KPI-3** | Positional Accuracy | **Horizontal Positional Offset ($\Delta XY$)** | $\Delta XY = \sqrt{(X_{\text{obs}} - X_{\text{ref}})^2 + (Y_{\text{obs}} - Y_{\text{ref}})^2}$ (meters) queried in PostGIS/QGIS against ground-truth reference coordinates. | Severe drift (`> 100 m` to `> 1,000 km` / `(0,0)` fallback) | **Sub-meter / exact match** ($\Delta XY \approx 0\text{ m}$) for aligned Profile C |
| **KPI-4** | Positional Accuracy | **Vertical Positional Offset ($\Delta Z$)** | $\Delta Z = \lvert Z_{\text{obs}} - Z_{\text{ref}} \rvert$ (meters) comparing ingested 3DCityDB Z-coordinates against reference elevation (`OrthogonalHeight` / `RefElevation`). | Unchecked vertical datum or unit-scaling offset | **Exact elevation alignment** ($\Delta Z \approx 0\text{ m}$) for aligned Profile C |
| **KPI-5** | Geometric Orientation | **Orientation / Azimuth Discrepancy ($\Delta \theta$)** | $\Delta \theta = \lvert \theta_{\text{TrueNorth}} - \theta_{\text{MapConv}} \rvert$ (degrees) comparing `LoGeoRef 40` and `LoGeoRef 50` rotations and observed GIS footprint azimuth. | Silent rotation mismatch between BIM north and grid north | **Zero unexplained angular drift** ($\Delta \theta < 0.01^\circ$) |
| **KPI-6** | Database Integrity | **3D Spatial Envelope & Feature Retention Sanity Check** | PostGIS `ST_3DExtent` bounding-box comparison + element retention ratio $R_{\text{feat}} = N_{\text{CityGML}} / N_{\text{IFC}}$ for `Building`, `BuildingStorey`, and core elements (*Kim, 2026*). | Unmonitored bounding-box clipping or silent object drops | **Verified 3D bounding envelope** and transparent retention audit per testbed run |
| **KPI-7** | Operational Efficiency | **Automated Audit Execution & Reproducibility** | Wall-clock runtime (`s`) and hash-deterministic generation of `JSON` + `Markdown` readiness reports vs. manual GIS visual inspection. | Slow, non-repeatable post-hoc visual inspection in GIS | **Automated `< 5 s` per model**, 100% deterministic & version-controlled |

### Experimental Results Summary Matrix *(To Be Populated in Phase 3)*

| Test Profile | Tier 1 (IDS 1.0) | Tier 2 (Python) | KPI-1: Highest Valid LoGeoRef | KPI-2: Alignment Status | KPI-3: $\Delta XY$ (m) | KPI-4: $\Delta Z$ (m) | KPI-5: $\Delta \theta$ (°) | KPI-6: `ST_3DExtent` / Retention |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Profile A (Missing)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* |
| **Profile B (Partial)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* |
| **Profile C (Aligned 50)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* |
| **Profile D (Conflicting)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* | *Pending* |

---

## Research Scope & Explicit Boundaries

Consistent with *Liu et al. (2017)*—who demonstrate that tightly scoped BIM–GIS frameworks achieve higher effectiveness and lower information loss—explicit boundaries separate core thesis deliverables from excluded concerns:

| Dimension | In Scope (Core Thesis Focus) | Out of Scope (Excluded / Sanity Check Only) |
| :--- | :--- | :--- |
| **Georeferencing & CRS Diagnostics** | Automated evaluation of IFC 4 `LoGeoRef (10–50)` readiness, highest valid level classification, and mathematical cross-level alignment vs. contradiction detection (`IfcSite`, `ObjectPlacement`, `WorldCoordinateSystem`, `IfcMapConversion`, `IfcProjectedCRS`). | Automated re-authoring or silent auto-repair of broken BIM source files inside authoring software (Bonsai/BlenderBIM is used strictly to prepare controlled test cases). |
| **Semantics & Property Sets (`Psets`)** | Basic spatial container verification (`IfcProject`, `IfcSite`, `IfcBuilding`, `IfcBuildingStorey`) and feature count / 3D extent retention (`ST_3DExtent`) strictly as an integrity sanity check. | Full semantic property-set (`Pset`) mapping, RDF/LPG knowledge graph construction, custom CityGML ADE authoring, or indoor room/MEP semantic enrichment. |
| **Schema & Tooling Stack** | 100% open-source, reproducible pipeline: IFC 4 (`ISO 16739-1`), IDS 1.0 (`IfcTester`), Python (`IfcOpenShell`), open-source IFC-to-CityGML 3.0 converters, 3DCityDB v5 (Docker/PostGIS), and QGIS. | Proprietary ETL middleware (Safe Software FME, ArcGIS Data Interoperability), commercial cloud BIM/GIS platforms, or non-CityGML 3.0 outputs (e.g., 3D Tiles, I3S). |
| **Building Typology & Scale** | Multi-story architectural/structural building models evaluated across four controlled georeferencing profiles in isolated 3DCityDB v5 databases. | City-wide batch ingestion of heterogeneous civil infrastructure (bridges, tunnels, roads, terrain/DTM) or real-time IoT sensor streams. |

---

## Open-Source Technology Stack

| Pipeline Stage | Open Standard / Specification | Open-Source Tooling |
| :--- | :--- | :--- |
| **BIM Inspection & Test Case Prep** | IFC 4 (`ISO 16739-1:2018`) | Bonsai (BlenderBIM), FZKViewer |
| **Tier 1 Declarative Validation** | buildingSMART IDS 1.0 (`XSD/XML`) | `IfcTester` (Python) |
| **Tier 2 Semantic & Geometric Audit** | LoGeoRef (10–50) Framework | Python 3, `IfcOpenShell` |
| **Schema Transformation** | IFC 4 → OGC CityGML 3.0 (`OGC 20-010`) | TUM `ifc-to-citygml3`, IDIBAU `ifc2citygml` |
| **3D Spatial Database** | OGC CityGML 3.0 Relational Schema | Docker, PostgreSQL + PostGIS, 3DCityDB v5 (`citydb-tool`) |
| **GIS Inspection & Spatial Analysis** | OGC Simple Features / EPSG Registry | QGIS (LTR), OpenStreetMap / Projected Reference Grids |

---

## Repository Structure & Quick Start

```text
geobim-ids-ifc-citygml3/
├── 01_ids_rules/
│   └── check_logeo_ref.ids           # Complete, verified IDS 1.0 suite (LGR-10 through LGR-50B)
├── 02_scripts/
│   └── audit_logeo_ref_semantics.py  # Tier 2 IfcOpenShell semantic & contradiction auditor (In Progress)
├── 03_database_docker/               # Reproducible 3DCityDB v5 (Docker/PostGIS) & citydb-tool workflows
├── 04_qgis_analysis/                 # QGIS projects, CRS checks, OSM overlays & PostGIS SQL queries
├── 05_sample_data/                   # Controlled IFC 4 test cases (Profiles A–D) & reference coordinates
├── docs/                             # Architecture diagrams, sample JSON/MD reports & experiment notes
├── LICENSE                           # MIT License
└── README.md                         # Thesis overview, workflow, KPIs & documentation
```

### Quick Start (Running the Two-Tier Gate)

**1. Install Python Dependencies**
```bash
pip install ifcopenshell ifctester
```

**2. Run Tier 1 — Declarative IDS 1.0 Validation (`IfcTester`)**
```bash
python -m ifctester 01_ids_rules/check_logeo_ref.ids path/to/model.ifc
```

**3. Run Tier 2 — Procedural Semantic & Contradiction Audit (`IfcOpenShell`)**
```bash
python 02_scripts/audit_logeo_ref_semantics.py path/to/model.ifc
```

---

## Thesis Work Plan & Live Progress

| Phase | Key Activities & Deliverables | Status |
| :--- | :--- | :--- |
| **Phase 1 · Pipeline & Testbed Setup** | Configure Dockerized 3DCityDB v5 (PostgreSQL/PostGIS), `citydb-tool`, IFC-to-CityGML 3.0 conversion, and QGIS PostGIS inspection workflow. |  **Completed** |
| **Phase 2 · Two-Tier Gate Development** | • Tier 1 IDS 1.0 suite (`01_ids_rules/check_logeo_ref.ids`, `LGR-10`–`LGR-50B` + EPSG regex) — **Completed & Verified**<br>• Tier 2 Python semantic traversal, unit scaling & cross-level contradiction engine (`02_scripts/`) — **In Progress**<br>• Automated batch JSON/Markdown report exporter — **Next** |  **In Progress** |
| **Phase 3 · Controlled Dataset Experiments** | Execute Profiles A–D (missing, partial, aligned, conflicting) through the gate and into isolated 3DCityDB v5 databases; measure KPI-1 through KPI-7. |  **Planned** |
| **Phase 4 · Quantitative Synthesis & Writing** | Populate benchmark tables, analyze failure modes vs. gate interception, and finalize Master’s thesis manuscript. |  **Planned** |

---

## References

* Alashi, A. T. Y., & Ertekin, Ö. (2026). City Information Modeling for Urban Planning: A Systematic Review of Workflows, Validation, and Maturity. *Buildings*, 16(13), 2573. https://doi.org/10.3390/buildings16132573
* Azari, P., Li, S., & Shaker, A. (2025). An Effective Approach to Geometric and Semantic BIM/GIS Data Integration for Urban Digital Twin. *ISPRS International Journal of Geo-Information*, 14(12), 478. https://doi.org/10.3390/ijgi14120478
* Bigai, S., & Santos, E. T. (2024). Implementing Information Delivery Specification (IDS) encoding for a BIM object standard based on model uses. *Proceedings of the 41st International Conference of CIB W78*, Marrakech, Morocco.
* buildingSMART International. (2024). *Information Delivery Specification (IDS) 1.0 Standard*. https://standards.buildingsmart.org/IDS/
* Cerovšek, T., & Omar, M. (2025). Advancing Semantic Enrichment Compliance in BIM: An Ontology-Based Framework and IDS Evaluation. *Buildings*, 15(15), 2621. https://doi.org/10.3390/buildings15152621
* Clemen, C., & Görne, H. (2019). Level of Georeferencing (LoGeoRef) using IFC for BIM. *Journal of Geodesy, Cartography and Cadastre*, 10, 15–20.
* de Marco, G., Slongo, C., & Siegele, D. (2024). Enriching Building Information Modeling Models through Information Delivery Specification. *Buildings*, 14(7), 2206. https://doi.org/10.3390/buildings14072206
* Deng, Z., Hijazi, I., & Kolbe, T. H. (2025). CityGML 3.0 as a Hub: Integrating BIM, GIS, and Point Cloud Data for 3D Streetspace Modeling Comprising Roads, Bridges and Tunnels. *ISPRS Annals*, X-4/W6-2025, 65–72. https://doi.org/10.5194/isprs-annals-X-4-W6-2025-65-2025
* El Yamani, S., Hajji, R., & Billen, R. (2023). IFC-CityGML Data Integration for 3D Property Valuation. *ISPRS International Journal of Geo-Information*, 12(9), 351. https://doi.org/10.3390/ijgi12090351
* Fischer, S., Urban, H., Schranz, C., & Zucker, G. (2025). Bridging the Gap Between Tabular Information Requirements and the Information Delivery Specification (IDS). *Buildings*, 15(7), 1017. https://doi.org/10.3390/buildings15071017
* ISO. (2018). *Industry Foundation Classes (IFC) for data sharing in the construction and facility management industries — Part 1: Data schema (ISO 16739-1:2018)*.
* Kasprzyk, J.-P., Nys, G.-A., & Billen, R. (2024). Towards a multi-database CityGML environment adapted to big geodata issues of urban digital twins. *ISPRS Archives*, XLVIII-4/W10-2024, 101–106. https://doi.org/10.5194/isprs-archives-XLVIII-4-W10-2024-101-2024
* Kim, J. (2026). Direct Translation Versus Semantic Reinterpretation in IFC-to-CityGML 3.0 Conversion: Assessing Traceability and Quantity Preservation Through RDF Knowledge Graphs. *ISPRS International Journal of Geo-Information*, 15(11), 483. https://doi.org/10.3390/ijgi15110483
* Kładź, M., & Borkowski, A. S. (2025). IDS Standard and bSDD Service as Tools for Automating Information Exchange and Verification in Projects Implemented in the BIM Methodology. *Buildings*, 15(3), 378. https://doi.org/10.3390/buildings15030378
* Lam, P.-D., Gu, B.-H., Lam, H.-K., Ok, S.-Y., & Lee, S.-H. (2024). Digital Twin Smart City: Integrating IFC and CityGML with Semantic Graph for Advanced 3D City Model Visualization. *Sensors*, 24(12), 3761. https://doi.org/10.3390/s24123761
* Liu, X., Wang, X., Wright, G., Cheng, J. C. P., Li, X., & Liu, R. (2017). A State-of-the-Art Review on the Integration of Building Information Modeling (BIM) and Geographic Information System (GIS). *ISPRS International Journal of Geo-Information*, 6(2), 53. https://doi.org/10.3390/ijgi6020053
* OGC. (2021). *OGC City Geography Markup Language (CityGML) Part 1: Conceptual Model Standard (Version 3.0, OGC 20-010)*.
* Savalskii, D. (2025). *Integrating Building Information Modeling (BIM) and Geographic Information Systems (GIS) for Enhanced Management and Efficiency of Urban Infrastructure in Smart Cities* [Master's thesis, Hochschule für Technik Stuttgart].
* Tan, Y., Liang, Y., & Zhu, J. (2023). CityGML in the Integration of BIM and the GIS: Challenges and Opportunities. *Buildings*, 13(7), 1758. https://doi.org/10.3390/buildings13071758

---

## License

This repository is released under the **MIT License** — see [`LICENSE`](LICENSE) for full terms. Open standards, open code, reproducible research.
