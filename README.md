# Pre-Conversion Georeferencing Diagnostics for BIM-to-GIS Integration: Validating IFC 4 LoGeoRef Readiness for CityGML 3.0 and 3DCityDB v5

> **Status:** Active Research — Master of Qualification and Specialization in BIM and Management Thesis  
> **Approach:** 100% Open Standards & Open-Source Tooling (Zero Proprietary Middleware)

## Overview

Building Information Modeling (BIM) and Geographic Information Systems (GIS) rely on different spatial reference models, coordinate conventions, and data structures. In practice, **IFC 4** exports often suffer from incomplete georeferencing, mixed or unverified `LoGeoRef` levels, and silent contradictions across spatial/CRS definitions—creating positional errors, ambiguity, and integration issues when brought into 3D urban GIS environments.

This repository hosts a reproducible, open-source **pre-conversion georeferencing diagnostic and integration pipeline** using **buildingSMART IDS (`IfcTester`)** and **Python (`IfcOpenShell`)** to evaluate **LoGeoRef (10–50)** readiness, determine the highest valid level, and detect cross-level alignment or contradictions before transforming **IFC 4** models into **OGC CityGML 3.0**, storing them in **3DCityDB v5**, and inspecting/analyzing them in **QGIS**.

---

## Core Objectives

1. **Baseline & Failure Mode Audit:** Examine how missing, partial, or conflicting georeferencing definitions in **IFC 4** models behave across **LoGeoRef** levels and downstream **CityGML 3.0 / 3DCityDB v5** integration.
2. **Multi-Level Readiness & Alignment Gate:** Combine **IDS (`IfcTester`)** structural/attribute checks with **Python (`IfcOpenShell`)** diagnostic logic to identify present vs. valid `LoGeoRef (10–50)` levels, report the highest valid level, and flag alignment or contradictions across coexisting representations.
3. **Downstream GIS Integration Testbed:** Execute reproducible **IFC 4 → CityGML 3.0** conversion and **3DCityDB v5 (PostgreSQL/PostGIS)** ingestion to evaluate spatial placement, alignment, and readiness outcomes in a GIS context.
4. **Reproducible Reporting & Evaluation:** Generate deterministic, repeatable readiness and alignment reports with clear quantitative and spatial indicators across test cases.

---

## Open-Source Technology Stack

| Pipeline Stage | Open Standard / Target | Open-Source Tooling |
| :--- | :--- | :--- |
| **BIM Inspection & Authoring** | IFC 4 (ISO 16739-1) | Bonsai (BlenderBIM), FZKViewer |
| **GeoRef Readiness & Alignment Gate** | buildingSMART IDS, LoGeoRef (10–50) | Python, IfcOpenShell, IfcTester |
| **Schema Transformation** | IFC 4 → CityGML 3.0 | TUM `ifc-to-citygml3`, IDIBAU `ifc2citygml` |
| **3D Spatial Database** | OGC CityGML 3.0 | Docker, PostgreSQL + PostGIS, 3DCityDB v5 |
| **GIS Inspection & Spatial Checks** | OGC Simple Features / EPSG | QGIS (LTR), OpenStreetMap / Reference Layers |

---

## Planned Repository Structure

- **`01_ids_rules/`** — Machine-readable IDS XML rules for `LoGeoRef (10–50)` entity, attribute, and type checks.
- **`02_scripts/`** — Python automation scripts (`IfcOpenShell` inspection, `IfcTester` execution, cross-level alignment/contradiction logic, and readiness reporting).
- **`03_database_docker/`** — Reproducible **3DCityDB v5 (PostgreSQL/PostGIS)** setup and `citydb-tool` import/export workflows.
- **`04_qgis_analysis/`** — QGIS projects, spatial checks, and reference layer comparisons.
- **`05_sample_data/`** — Controlled IFC 4 test cases (missing, partial, aligned, and conflicting georeferencing) and reference datasets.
- **`docs/`** — Architecture diagrams, diagnostic report examples, and experiment notes.

---

## Evaluation Metrics (To Be Populated)

| Metric / Indicator | Baseline / Unvalidated Case | Validated / Aligned Case |
| :--- | :--- | :--- |
| **Highest Valid LoGeoRef Level** | *Pending test runs* | *Reported per model (10–50)* |
| **Cross-Level Alignment Status** | *Unchecked / potential conflict* | *Aligned vs. Contradicting flagged* |
| **Horizontal / Vertical Offset (ΔXY / ΔZ)** | *Pending baseline test* | *Measured against reference / CRS* |
| **Diagnostic Audit Execution** | *Manual inspection* | *Automated & deterministic* |

---

## License

This repository is released under the **MIT License** — see the `LICENSE` file for details. Open standards, open code, reproducible research.
