# PROJECT BLUEPRINT & SYSTEM DESIGN DOCUMENT

---

## 1. Cover Page & Document Information

| Document Metadata | Verified Value |
| :--- | :--- |
| **Project Name** | Smart Supply Chain & Delivery Performance Control Tower |
| **Project Subtitle** | Centralized Logistics Performance Monitoring, Profitability Analytics & Order-Level Delivery-Risk Prioritization System |
| **Project Category** | Data Analytics & Business Intelligence (7-Day Portfolio Project, Intermediate Level) |
| **Document Title** | Project Blueprint & System Design Document |
| **Document Version** | `v1.0.0` (Pre-Implementation Blueprint Baseline) |
| **Preparation Date** | `2026-12-18` |
| **Project Status** | **Pre-Implementation / Day 0 Blueprint** *(Workspace currently contains documentation & diagrams only; no SQL, Python, or Power BI code has been written yet)* |
| **Technology Overview** | Microsoft SQL Server Express (`MSSQL$SQLEXPRESS`), Python `3.12.7`, Power BI Desktop, Microsoft Excel, PowerPoint, Git/GitHub |
| **Target Operating System** | Microsoft Windows |
| **Project Directory** | `f:\data science\Smart Supply Chain & Delivery Performance Control Tower` *(Git repository not yet initialized)* |
| **Target Dataset** | DataCo Smart Supply Chain Dataset (Mendeley Data, CC BY 4.0 — *not yet downloaded to workspace*) |

---

### Table of Contents

1. [Cover Page & Document Information](#1-cover-page--document-information)
2. [Executive Summary](#2-executive-summary)
3. [Problem Statement & Proposed Solution](#3-problem-statement--proposed-solution)
4. [Objectives, Requirements & Specifications](#4-objectives-requirements--specifications)
5. [Technology Stack & Tools](#5-technology-stack--tools)
6. [Overall System Architecture](#6-overall-system-architecture)
7. [Detailed Component & Module Design](#7-detailed-component--module-design)
8. [Project Folder Structure](#8-project-folder-structure)
9. [Complete Workflow & Execution Flow](#9-complete-workflow--execution-flow)
10. [Data Flow & Processing Architecture](#10-data-flow--processing-architecture)
11. [Database Architecture & Design](#11-database-architecture--design)
12. [API & Integration Architecture](#12-api--integration-architecture)
13. [UI/UX & Application Design](#13-uiux--application-design)
14. [AI/ML & Risk-Scoring Architecture](#14-aiml--risk-scoring-architecture)
15. [Security Architecture](#15-security-architecture)
16. [Deployment & Infrastructure Architecture](#16-deployment--infrastructure-architecture)
17. [Testing & Quality Assurance](#17-testing--quality-assurance)
18. [Error Handling, Risks & Technical Limitations](#18-error-handling-risks--technical-limitations)
19. [Development Roadmap & Project Progress](#19-development-roadmap--project-progress)
20. [End-to-End Example Scenario](#20-end-to-end-example-scenario)
21. [Important Design Decisions & Trade-Offs](#21-important-design-decisions--trade-offs)
22. [Future Enhancements & Recommendations](#22-future-enhancements--recommendations)
23. [Project Setup & Execution Guide](#23-project-setup--execution-guide)
24. [Glossary & Learning Guide](#24-glossary--learning-guide)
25. [Reference & Traceability](#25-reference--traceability)

---

### List of Diagrams

- **Diagram 1:** High-Level System Architecture (`ARCHITECTURE_DIAGRAMS/01_high_level_architecture.png`)
- **Diagram 2:** Detailed Component & Module Interaction (`ARCHITECTURE_DIAGRAMS/02_component_architecture.png`)
- **Diagram 3:** 7-Day Implementation & Execution Workflow (`ARCHITECTURE_DIAGRAMS/03_execution_workflow.png`)
- **Diagram 4:** Level-1 Data Flow Diagram (`ARCHITECTURE_DIAGRAMS/04_data_flow_diagram.png`)
- **Diagram 5:** `SmartSupplyChainDB` Star Schema Entity Relationship Diagram (`ARCHITECTURE_DIAGRAMS/05_database_erd.png`)
- **Diagram 6:** Integration & Database Communication (`ARCHITECTURE_DIAGRAMS/06_integration_communication.png`)
- **Diagram 7:** End-to-End Operations Manager Sequence (`ARCHITECTURE_DIAGRAMS/07_end_to_end_sequence.png`)
- **Diagram 8:** Deployment & Infrastructure Architecture (`ARCHITECTURE_DIAGRAMS/08_deployment_architecture.png`)
- **Diagram 9:** Leakage-Free Risk Scoring & Optional ML Pipeline (`ARCHITECTURE_DIAGRAMS/09_risk_ml_pipeline.png`)
- **Diagram 10:** Power BI 4-Page Navigation & User Journey (`ARCHITECTURE_DIAGRAMS/10_powerbi_user_journey.png`)
- **Reference Figure 11:** User-Supplied Executive Control Tower Concept Mockup (`ARCHITECTURE_DIAGRAMS/references/ref_01_executive_overview_concept.png`)

### List of Tables

- **Table 1:** Project Metadata & Current Implementation Status
- **Table 2:** Functional, Non-Functional & Technical Requirements Specification
- **Table 3:** Technology Stack, Roles, Alternatives & Local Verification
- **Table 4:** Proposed DataCo Analytical Fields & Grain Notes
- **Table 5:** SQL Server Tables & Script Responsibilities (`SmartSupplyChainDB`)
- **Table 6:** Standardized KPI Definitions (SQL & DAX Single Source of Truth)
- **Table 7:** Database & BI Integration Contracts
- **Table 8:** Security Controls Audit (Implemented vs. Missing vs. Planned)
- **Table 9:** Planned QA & Validation Test Matrix
- **Table 10:** Confirmed Issues, Gaps & Risk Mitigations
- **Table 11:** 7-Day Implementation Schedule & Lifecycle Status
- **Table 12:** Technical Glossary Summary
- **Table 13:** Source Traceability & Verification Evidence

### Abbreviations

| Abbreviation | Meaning |
| :--- | :--- |
| **BI** | Business Intelligence |
| **CC BY 4.0** | Creative Commons Attribution 4.0 International License |
| **CSV** | Comma-Separated Values |
| **DAX** | Data Analysis Expressions (Power BI formula language) |
| **DFD** | Data Flow Diagram |
| **EDA** | Exploratory Data Analysis |
| **ERD** | Entity Relationship Diagram |
| **ETL** | Extract, Transform, Load |
| **FK / PK** | Foreign Key / Primary Key |
| **KPI** | Key Performance Indicator |
| **ML / RF** | Machine Learning / Random Forest |
| **ODBC** | Open Database Connectivity |
| **OTD / OTIF** | On-Time Delivery / On-Time In-Full |
| **PBIX** | Power BI Desktop File Format |
| **PII** | Personally Identifiable Information |
| **ROC-AUC** | Area Under the Receiver Operating Characteristic Curve |
| **T-SQL** | Transact-SQL (Microsoft SQL Server dialect) |

---

## 2. Executive Summary

### Plain-Language Overview

Imagine an airport air-traffic control tower, except instead of tracking airplanes, it watches customer orders moving from purchase to shipment and delivery. The **Smart Supply Chain & Delivery Performance Control Tower** is an analytics and reporting system designed to help logistics and operations managers immediately answer five practical questions:

1. **Are customer orders being delivered on time?**
2. **Where and why are delivery delays occurring?**
3. **Which shipping modes and regions perform poorly?**
4. **How do cancellations and delivery delays affect profitability?**
5. **Which orders should the operations team prioritize first?**

Rather than juggling disconnected spreadsheets where one team gets a different "Late %" than another, this system cleans the raw order data once in **Python**, stores it cleanly inside **Microsoft SQL Server**, scores each order's delivery risk (`0–100`) using transparent business rules, and presents interactive **Power BI** dashboards backed by **Excel** and **PowerPoint** executive reports.

### Technical Summary & Current Status

- **Target Outcome:** An auditable, portfolio-ready Data Analytics & BI solution delivered across a focused **7-day schedule** (`~40 hours`), with optional Machine Learning (`Random Forest`) strictly gated behind completion of all core SQL, Python, and Power BI deliverables.
- **Intended Users:** Logistics & Supply Chain Managers, Operations Analysts, Regional Dispatch Leads, and Portfolio Reviewers / Hiring Managers.
- **Current Implementation Status (Verified):** **Day 0 — Blueprint & Environment Verification Only.** Direct inspection of `f:\data science\Smart Supply Chain & Delivery Performance Control Tower` confirms that the workspace previously contained zero project files and no `.git` repository. Local Windows prerequisites (`Python 3.12.7`, `pandas`, `pyodbc`, `sqlalchemy`, `scikit-learn`, `MSSQL$SQLEXPRESS`, `sqlcmd v17`, and `ODBC Driver 17 & 18`) are **verified installed and running**. Source code, SQL scripts, downloaded CSV data, Power BI `.pbix`, Excel, and PowerPoint files are **Not Implemented** yet.

---

## 3. Problem Statement & Proposed Solution

### Background & Existing Problem

Logistics teams working with historical order-fulfillment logs often face three operational blind spots:

1. **Inconsistent Metric Definitions:** When sales, operations, and finance teams calculate "On-Time %" or "Profit per Order" separately in spreadsheets, order-line duplication (`180,519` line items across fewer distinct orders) inflates counts and distorts profit.
2. **Lagging Visibility Without Root Cause:** Static summary reports show *overall* late rates but fail to isolate whether delays cluster in specific **Shipping Modes** (`Standard Class` vs. `First Class`), **Markets/Regions**, or **Product Categories**.
3. **No Order-Level Triage:** Even when teams know delays happen, they lack a simple priority queue ranking which orders carry the highest operational risk and what action to take.

### Proposed Solution

Build a single-source-of-truth analytical architecture:

- **Python Cleaning & PII Sanitization:** Inspect the DataCo CSV, remove unnecessary personal fields (names, emails, passwords, street addresses), standardize dates/categories, and verify order-item vs. order-level grain.
- **SQL Server Analytical Star Schema:** Load cleaned records into `SmartSupplyChainDB`, separate line-level metrics (`FactOrderLine`) from order-level delivery & profit metrics (`FactOrderRisk`), and publish canonical KPI SQL views.
- **Rule-Based Delivery-Risk Prioritization (0–100):** Compute transparent, leakage-free order risk scores calibrated from earlier-period historical patterns and classify orders into `High (70–100)`, `Medium (40–69)`, and `Low (0–39)` tiers with suggested operational actions.
- **4-Page Power BI Control Tower:** Connect Power BI Desktop to the SQL Server star schema and KPI views using aligned DAX measures across *Executive Overview*, *Shipping Performance*, *Regional & Product Analysis*, and *Delivery Risk & Profitability*.

### Scope vs. Out-of-Scope

| In Scope (7-Day Core) | Optional Extension (Day 7 Buffer Only) | Explicitly Out of Scope (Future Scope) |
| :--- | :--- | :--- |
| DataCo CSV profiling, cleaning & PII removal | Random Forest classifier on `Late_delivery_risk` | Live GPS / carrier API shipment tracking |
| `SmartSupplyChainDB` staging, star schema & KPI views | Feature importance comparison vs. rule baseline | Real-time streaming ingestion (Kafka/webhooks) |
| Python EDA notebooks & statistical charts | — | Custom web application (React/FastAPI) |
| Rule-based 0–100 order risk scoring | — | Automated email alerting & Power BI Service gateway |
| 4-page Power BI dashboard + DAX | — | ERP / warehouse barcode operational write-back |
| Excel analytical workbook & 15-slide PowerPoint | — | Multi-tenant user authentication / RBAC |

---

## 4. Objectives, Requirements & Specifications

### A. Functional Requirements

| Req ID | Requirement Description | Inputs | Expected System Behavior / Output | Priority | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FR-01** | Ingest & profile DataCo CSV (`~180,519 x 53`) | Raw CSV file | Document shape, types, nulls, duplicates, date ranges, and grain rules | Must | **Planned** |
| **FR-02** | Strip customer PII prior to database load | Raw CSV | Drop names, emails, passwords, street addresses; export clean CSV | Must | **Planned** |
| **FR-03** | Build `SmartSupplyChainDB` staging & star schema | Clean CSV | Populate `FactOrderLine`, `FactOrderRisk`, and 5 dimension tables | Must | **Planned** |
| **FR-04** | Implement standardized SQL KPI views | Star schema tables | Calculate Total Orders, OTD %, Late %, Avg Shipping Days, Delay, Cancellation Rate, Sales, Profit, Profit/Order | Must | **Planned** |
| **FR-05** | Perform Python EDA across 5 analytical modules | SQL Server tables | Generate summary tables & PNG charts for delivery, cancellations, profit, and risk | Must | **Planned** |
| **FR-06** | Calculate rule-based order risk score (`0–100`) | Pre-delivery order attributes | Assign `RiskScore`, `RiskCategory` (`High`/`Medium`/`Low`), and `ExpectedAction` | Must | **Planned** |
| **FR-07** | Build 4-page interactive Power BI dashboard | SQL Server views + DAX | Render Executive Overview, Shipping, Regional/Product, and Risk & Profitability pages | Must | **Planned** |
| **FR-08** | Enforce SQL-to-Power BI KPI parity | SQL views & DAX measures | Match KPI figures within `0.0%` rounding tolerance across identical filters | Must | **Planned** |
| **FR-09** | Produce supporting Excel & PowerPoint reports | Validated KPIs & charts | Deliver `Supply_Chain_Analysis.xlsx` and 15-slide `Smart_Supply_Chain_Project.pptx` | Must | **Planned** |
| **FR-10** | Optional Random Forest classifier | Chronological split features | Train & benchmark against simple baseline without post-delivery leakage | Optional | **Proposed** |

### B. Non-Functional Requirements

| Req ID | Category | Specification | Verification Approach | Status |
| :--- | :--- | :--- | :--- | :--- |
| **NFR-01** | **Data Accuracy** | Zero double-counting of `Order Id` or order-level profit across multi-item orders | SQL vs. Pandas grain audit | **Planned** |
| **NFR-02** | **Privacy** | Zero customer PII (`Fname`, `Lname`, `Email`, `Password`, `Street`) in DB or GitHub | Column inspection + `.gitignore` check | **Planned** |
| **NFR-03** | **Leakage Integrity** | Risk scoring & optional ML exclude actual shipping days, delivery status, and target | Feature allowlist audit | **Planned** |
| **NFR-04** | **Usability** | Consistent 16:9 (`1280x720`) layout, reset-filter buttons, tooltips, semantic colors | Visual & slicer walkthrough | **Planned** |
| **NFR-05** | **Performance** | Power BI Import mode responds to slicer changes cleanly (`< 2 s` interactive refresh) | Manual slicer testing | **Planned** |
| **NFR-06** | **Maintainability** | Numbered SQL scripts (`01`–`10`), modular Python scripts, Git history & README | Code review & clean reproduction check | **Planned** |
| **NFR-07** | **Compatibility** | Runs locally on Windows with SQL Server Express, Python 3.12, and Power BI Desktop | Local environment execution | **Verified Prereq** |

### C. Technical Requirements (Environment Audit)

- **Operating System:** Microsoft Windows *(Verified)*.
- **Database Engine:** Microsoft SQL Server Express (`MSSQL$SQLEXPRESS` service verified **Running**; `sqlcmd v17.0.1000.7` verified installed; **ODBC Driver 17 & 18 for SQL Server** verified installed).
- **Python Environment:** `Python 3.12.7` with `pandas`, `numpy`, `matplotlib`, `seaborn`, `sqlalchemy`, `pyodbc`, `openpyxl`, `scikit-learn`, `jupyter` *(all verified installed)*.
- **BI & Office Tools:** Power BI Desktop, Microsoft Excel, Microsoft PowerPoint *(Power BI Desktop installation not verified via CLI; required by Day 5)*.
- **Development & Source Control:** VS Code, Jupyter Notebook, Git (`git` verified installed; repository not yet initialized).

---

## 5. Technology Stack & Tools

| Technology / Tool | Category | Purpose | Why It Is Used | Where It Is Used | Verification Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Microsoft SQL Server Express** | Analytical RDBMS | Central star-schema warehouse & KPI view layer | Keeps KPI logic in one authoritative place instead of duplicating formulas across tools | `sql/` (`SmartSupplyChainDB`) | **Verified Running** (`MSSQL$SQLEXPRESS`) |
| **T-SQL & `sqlcmd`** | Query Language / CLI | Staging validation, cleaning transforms, dimensions, facts, views | Native SQL Server execution and reproducible numbered DDL/DML scripts | `sql/01`–`10_*.sql` | **Verified Installed** (`sqlcmd v17`) |
| **Python 3.12.7** | Programming Language | Data profiling, PII removal, EDA, risk scoring & optional ML | Industry-standard data manipulation and statistical plotting ecosystem | `python/`, `notebooks/` | **Verified Installed** |
| **Pandas & NumPy** | Data Processing | CSV inspection, cleaning, aggregations, rule calculations | Fast vectorized handling of `~180k` rows | `cleaning.py`, `risk_scoring.py` | **Verified Installed** |
| **SQLAlchemy & PyODBC** | DB Connectivity | Reading SQL views into Python and writing `FactOrderRisk` back | Clean connection pooling via Windows ODBC Driver 17/18 | `python/database.py` | **Verified Installed** |
| **Matplotlib & Seaborn** | Visualization | Exploratory charts for delivery trends, delays, profit & risk | Produces high-resolution static charts for notebooks and PowerPoint | `notebooks/`, `assets/charts/` | **Verified Installed** |
| **Scikit-learn & Joblib** | Machine Learning *(Optional)* | Random Forest classifier baseline & model serialization | Clean chronological split, evaluation metrics, and reproducible persistence | `notebooks/03_risk_analysis.ipynb` | **Verified Installed** (`sklearn`; `joblib` with sklearn) |
| **Power BI Desktop** | BI Dashboarding | 4-page interactive Control Tower (`16:9`, `1280x720`) + DAX | Core portfolio deliverable for executive & operational decision support | `powerbi/Smart_Supply_Chain.pbix` | **Planned** *(User-confirmed tool)* |
| **Microsoft Excel** | Supporting Reporting | `Supply_Chain_Analysis.xlsx` with PivotTables & KPI summaries | Provides downloadable, auditable tabular backup alongside BI visuals | `excel/` | **Planned** |
| **Microsoft PowerPoint** | Presentation | 15-slide executive storytelling deck | Summarizes business problem, findings, dashboard & recommendations | `presentation/` | **Planned** |
| **Git & GitHub** | Version Control | Track code/docs and publish portfolio repository | Demonstrates professional workflow without leaking PII or raw data | `.gitignore`, `README.md` | **Git Installed** *(Repo pending init)* |

### Design Alternatives Noted in Blueprint

1. **Rule-Based Risk Scoring (Selected for Core) vs. ML-First (Deferred to Optional):** Within a strict 7-day deadline, deterministic 0–100 business rules guarantee explainability, zero black-box debugging delays, and full completion of the 4 Power BI pages before attempting a Random Forest model.
2. **SQL Server Centralized Views (Selected) vs. Power Query-Only Transformations:** Putting cleaning, star-schema joins, and KPI views inside SQL Server prevents metric drift between Python notebooks, Excel reports, and Power BI DAX.

---

## 6. Overall System Architecture

### A. Architecture Pattern

The system follows a **Layered Analytical Pipeline & Star-Schema BI Architecture** (an analytical equivalent of a modular layered monolith):

1. **Ingestion & Preparation Layer (Python):** Reads raw CSV data, enforces privacy by stripping PII, validates quality, and emits a clean intermediate dataset.
2. **Data Warehouse & Semantic View Layer (SQL Server):** Separates raw staging (`stg_DataCoSupplyChain`) from the normalized analytical **Star Schema** (`FactOrderLine`, `FactOrderRisk`, `DimDate`, `DimProduct`, `DimCustomer`, `DimGeography`, `DimShippingMode`) and exposes standardized SQL views.
3. **Analytics & Scoring Layer (Python):** Connects to SQL Server via ODBC to run exploratory diagnostics and compute order-level `0–100` delivery-risk scores (plus optional ML).
4. **Presentation Layer (Power BI, Excel, PowerPoint):** Consumes SQL Server tables/views directly for interactive slicing, tabular summaries, and executive storytelling.

### B. High-Level System Architecture Diagram

![Diagram 1: High-Level System Architecture](ARCHITECTURE_DIAGRAMS/01_high_level_architecture.png)

*Caption — Diagram 1: End-to-end layered architecture connecting raw DataCo CSV ingestion through Python cleaning, SQL Server star schema & views, Python EDA/risk scoring, and BI/office outputs. All implementation components are currently **Planned**.*

### C. Component Roles & Boundaries

- **Raw Source Boundary:** External DataCo CSV stays exclusively inside `data/raw/` (gitignored) and never enters GitHub.
- **Privacy Boundary:** PII columns are removed in `python/cleaning.py` *before* loading `stg_DataCoSupplyChain`, ensuring SQL Server and Power BI never hold sensitive personal customer records.
- **Grain Boundary:** Line-level sales/quantity/discount reside in `FactOrderLine` (`OrderItemId` grain), while order-level delivery status, delay days, order profit, and risk score reside in `FactOrderRisk` (`OrderId` grain).

---

## 7. Detailed Component & Module Design

![Diagram 2: Detailed Component & Module Interaction](ARCHITECTURE_DIAGRAMS/02_component_architecture.png)

*Caption — Diagram 2: Internal dependencies among planned Python modules, numbered T-SQL scripts (`01`–`10`), Power BI model/DAX, and reporting artifacts.*

| Module / Script Group | Purpose & Responsibilities | Inputs | Processing Logic | Outputs | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`python/database.py`** | Centralize SQL Server Express ODBC connection | Env vars / local Windows Auth config | Build SQLAlchemy engine (`ODBC Driver 17/18`, `TrustServerCertificate=yes`), expose read/write helpers | Reusable DB engine & session helper | **Planned** |
| **`python/cleaning.py`** | Clean raw DataCo CSV & enforce privacy | `data/raw/DataCoSupplyChainDataset.csv` | Drop PII columns, parse dates, standardize text, validate negative values, flag anomalies | `data/processed/clean_supply_chain.csv`, quality stats | **Planned** |
| **`notebooks/01_data_profiling.ipynb`** | First-pass audit of 53 columns & grain | Raw CSV | Compute missingness, duplicate `Order Id` vs `Order Item Id`, profit field consistency, `Late_delivery_risk` parity | `reports/data_quality_report.md` | **Planned** |
| **`sql/01`–`04_*.sql`** | Database setup, staging & T-SQL validation | Clean CSV | Create `SmartSupplyChainDB`, `stg_DataCoSupplyChain`, run type/null/range SQL checks | Validated staging table | **Planned** |
| **`sql/05`–`06_*.sql`** | Star schema DDL & population | Validated staging | Populate 5 dimensions (`DimDate`, `DimProduct`, `DimCustomer`, `DimGeography`, `DimShippingMode`), `FactOrderLine`, `FactOrderRisk` | Star schema tables | **Planned** |
| **`sql/07`–`10_*.sql`** | Canonical KPI views & deep-dive SQL scripts | Star schema tables | Define `vw_DeliveryPerformance`, `vw_RegionalPerformance`, `vw_Profitability` + delivery/profit/risk queries | SQL analytical views & query outputs | **Planned** |
| **`notebooks/02_eda.ipynb`** | Multi-dimensional EDA & charts | SQL views / tables | Analyze delivery by mode/region/month, cancellations, and profitability vs. discounts | Charts (`assets/charts/`) & `reports/findings.md` | **Planned** |
| **`python/risk_scoring.py`** | Rule-based order risk engine (`0–100`) | `FactOrderRisk` pre-delivery attributes | Calibrate failure weights on earlier period, compute 0–100 score, tier (`High/Med/Low`), and `ExpectedAction` | Updated `FactOrderRisk` table + CSV backup | **Planned** |
| **`notebooks/03_risk_analysis.ipynb`** | Risk validation + optional Random Forest | `FactOrderRisk` | Verify tier separation (`High` vs `Low` actual late %); optionally train RF with chronological split | Risk charts & optional model metrics | **Planned** |
| **`powerbi/Smart_Supply_Chain.pbix`** | 4-page interactive Control Tower | SQL Server views & star schema | Implement relationships (`1:*` single-direction), `dax_measures.dax`, slicers, drill-through, and reset buttons | 4-page `.pbix` + dashboard screenshots | **Planned** |
| **`excel/Supply_Chain_Analysis.xlsx`** | Supporting analytical workbook | SQL views / cleaned aggregates | Build 10 structured tabs (`Read_Me` through `Risk_Analysis`) with PivotTables & conditional formatting | `.xlsx` workbook | **Planned** |
| **`presentation/Smart_Supply_Chain_Project.pptx`** | Executive storytelling deck | Findings, charts & PBIX screenshots | Compile 15 slides covering problem, architecture, KPIs, risk engine & recommendations | `.pptx` presentation | **Planned** |

---

## 8. Project Folder Structure

### Actual Observed Workspace (`2026-12-18`)

Prior to creating this documentation package, the workspace contained **zero files**. Currently, only `docs/` exists:

```text
Smart Supply Chain & Delivery Performance Control Tower/
└── docs/
    ├── PROJECT_BLUEPRINT.md
    ├── PROJECT_BLUEPRINT.pdf
    ├── PROJECT_GLOSSARY.md
    ├── BLUEPRINT_VALIDATION.md
    ├── build_blueprint_pdf.py
    └── ARCHITECTURE_DIAGRAMS/
        ├── 01..10_*.mmd / .svg / .png
        └── references/ref_01..05_*.png
```

### Target Repository Structure (`smart-supply-chain-control-tower/` — Planned)

```text
smart-supply-chain-control-tower/
├── data/                           # GITIGNORED: raw/ & processed/ CSVs (never commit PII)
│   ├── raw/                        # Original DataCoSupplyChainDataset.csv (Mendeley CC BY 4.0)
│   └── processed/                  # Cleaned, PII-free CSV ready for SQL Server staging
├── sql/
│   ├── 01_create_database.sql      # Create SmartSupplyChainDB
│   ├── 02_create_staging.sql       # Create stg_DataCoSupplyChain
│   ├── 03_data_validation.sql      # Missingness, duplicates, invalid date/value checks
│   ├── 04_data_cleaning.sql        # T-SQL standardization & staging hygiene
│   ├── 05_create_dimensions.sql    # DimDate, DimProduct, DimCustomer, DimGeography, DimShippingMode
│   ├── 06_create_fact_table.sql    # FactOrderLine & FactOrderRisk
│   ├── 07_create_kpi_views.sql     # vw_DeliveryPerformance, vw_RegionalPerformance, vw_Profitability
│   ├── 08_delivery_analysis.sql    # Mode, region & monthly late-delivery queries
│   ├── 09_profitability_analysis.sql # Profit/order, negative margin & discount queries
│   └── 10_risk_analysis.sql        # High-risk order distribution & financial exposure
├── notebooks/
│   ├── 01_data_profiling.ipynb     # Shape, 53-col audit, grain & profit check
│   ├── 02_eda.ipynb                # Delivery, cancellation & profitability charts
│   └── 03_risk_analysis.ipynb      # Rule-based score validation + optional RF extension
├── python/
│   ├── database.py                 # SQLAlchemy + PyODBC connection factory
│   ├── cleaning.py                 # Reusable PII removal & CSV cleaning script
│   └── risk_scoring.py             # Chronological rule-based 0-100 scorer & action mapper
├── powerbi/
│   ├── Smart_Supply_Chain.pbix     # 4-page Power BI Control Tower
│   └── dax_measures.dax            # Version-controlled DAX measure definitions
├── excel/
│   └── Supply_Chain_Analysis.xlsx  # 10-tab supporting Excel workbook
├── presentation/
│   └── Smart_Supply_Chain_Project.pptx # 15-slide executive summary deck
├── reports/
│   ├── data_quality_report.md      # Day 1 profiling findings
│   ├── findings.md                 # Quantified operational insights
│   └── recommendations.md          # Actionable logistics recommendations
├── assets/
│   ├── dashboard_screenshots/      # Exported high-res PNGs of all 4 Power BI pages
│   └── charts/                     # Matplotlib/Seaborn charts for README & PPTX
├── docs/                           # Blueprint, glossary, architecture & data dictionary
├── .gitignore                      # Excludes data/, .env, __pycache__, .ipynb_checkpoints
├── requirements.txt                # Pinned Python dependencies
└── README.md                       # Setup, architecture, screenshots & CC BY 4.0 attribution
```

---

## 9. Complete Workflow & Execution Flow

### A. Overall Execution Sequence (10-Step Pipeline)

1. **Download & Inspect Dataset:** Acquire DataCo CSV (`~180,519 x 53`) into `data/raw/` and profile columns, missing values, date formats, and order vs. line grain.
2. **Environment & Repo Initialization:** Initialize `git`, configure `.gitignore` and `requirements.txt`, and verify local SQL Express connectivity.
3. **Python Cleaning & PII Stripping:** Run `python/cleaning.py` to drop personal fields, standardize categoricals, validate numeric/date constraints, and output `data/processed/clean_supply_chain.csv`.
4. **SQL Server Database Creation & Staging Load:** Run `01_create_database.sql` and `02_create_staging.sql`; bulk-load clean CSV into `stg_DataCoSupplyChain`.
5. **T-SQL Validation & Star Schema Build:** Run `03`–`07` SQL scripts to populate the 5 dimensions, `FactOrderLine`, `FactOrderRisk`, and canonical KPI views.
6. **Python Exploratory Analysis:** Execute `02_eda.ipynb` against SQL Server views to answer the 5 core business questions and export charts.
7. **Rule-Based Delivery-Risk Scoring:** Execute `python/risk_scoring.py` using chronological calibration (pre-delivery features only) and write `RiskScore`, `RiskCategory`, and `ExpectedAction` back to `FactOrderRisk`.
8. **Power BI Model, DAX & 4-Page Dashboard:** Connect Power BI Desktop to `SmartSupplyChainDB`, configure `1:*` single-direction relationships, implement DAX measures matching SQL views, and design Pages 1–4.
9. **KPI Parity QA, Excel & PowerPoint:** Reconcile SQL vs. Power BI totals across filter slices, generate `Supply_Chain_Analysis.xlsx` and `Smart_Supply_Chain_Project.pptx` using *actual verified numbers*.
10. **Optional ML & GitHub Publication:** If time permits on Day 7, run optional Random Forest baseline; finalize `README.md` with CC BY 4.0 attribution and push sanitized repository to GitHub.

### B. Implementation & Validation Flowchart

![Diagram 3: 7-Day Execution Workflow](ARCHITECTURE_DIAGRAMS/03_execution_workflow.png)

*Caption — Diagram 3: Sequential 7-day execution workflow with explicit quality gates (data grain verification on Day 1 and SQL-to-Power BI KPI parity on Day 5) before optional ML work.*

---

## 10. Data Flow & Processing Architecture

Unlike transactional web apps, data moves through this system in **controlled analytical batch stages** from raw external file to governed BI visuals.

![Diagram 4: Level-1 Data Flow Diagram](ARCHITECTURE_DIAGRAMS/04_data_flow_diagram.png)

*Caption — Diagram 4: Level-1 Data Flow Diagram distinguishing raw ingestion, PII filtering, grain separation (`FactOrderLine` vs. `FactOrderRisk`), pre-delivery risk scoring, and BI view consumption.*

### Key Data Transformations & Grain Rules

| Stage | Source | Destination | Transformation Applied | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **1. Raw Ingestion** | Mendeley DataCo CSV | `python/cleaning.py` | Read CSV (`latin1`/`utf-8` check), inspect 53 columns | Establish baseline profile without modifying source |
| **2. Privacy & Hygiene** | `python/cleaning.py` | `data/processed/` | Drop customer PII; parse `Order Date` & `shipping date`; flag invalid negatives | Prevent PII leakage and silent SQL parse errors |
| **3. Staging Load** | Clean CSV | `stg_DataCoSupplyChain` | Bulk/SQLAlchemy insert with typed columns | Preserve an auditable raw-clean landing zone |
| **4. Grain Split** | `stg_DataCoSupplyChain` | `FactOrderLine` & `FactOrderRisk` | Group distinct `Order Id` attributes into `FactOrderRisk`; keep `Order Item Id` rows in `FactOrderLine` | **Eliminates double-counting** of orders and order-level profit |
| **5. Risk Enrichment** | `FactOrderRisk` (pre-delivery cols) | `FactOrderRisk` (score cols) | Compute 0–100 score from earlier-period weights; assign tier & action | Enable operations prioritization without target leakage |
| **6. KPI Aggregation** | Star Schema Tables | SQL Views & Power BI | Standardized numerator/denominator filters (`Eligible Delivered` vs. `Cancelled`) | Guarantee identical KPIs in SQL, Excel & Power BI |

---

## 11. Database Architecture & Design

- **Database Engine:** Microsoft SQL Server Express (`localhost\SQLEXPRESS`), Database Name: **`SmartSupplyChainDB`** *(Planned — not yet created)*.
- **Design Rationale:** A **Star Schema** simplifies BI relationships (single-direction `1:*` filters from dimensions to facts), minimizes Power BI `.pbix` memory footprint, and isolates order-item grain (`FactOrderLine`) from order-header grain (`FactOrderRisk`).

### Entity Relationship Diagram (ERD)

![Diagram 5: SmartSupplyChainDB Star Schema ERD](ARCHITECTURE_DIAGRAMS/05_database_erd.png)

*Caption — Diagram 5: Proposed `SmartSupplyChainDB` Star Schema separating item-grain metrics (`FactOrderLine`) from distinct order-grain delivery & risk metrics (`FactOrderRisk`). Exact column names remain subject to Day 1 CSV verification.*

### Standardized KPI Calculation Framework

All SQL views (`07_create_kpi_views.sql`) and Power BI DAX measures (`powerbi/dax_measures.dax`) must implement these exact definitions:

| KPI Name | Mathematical Formula | Grain / Denominator Rule | Unit |
| :--- | :--- | :--- | :--- |
| **Total Orders** | `COUNT(DISTINCT OrderId)` | Order grain (`FactOrderRisk`) | Count |
| **On-Time Delivery %** | `On-Time Delivered Orders / Eligible Delivered Orders x 100` | Includes `Advance shipping` & `Shipping on time`; **excludes** canceled & suspected-fraud orders | `%` |
| **Late Delivery %** | `Late Delivered Orders / Eligible Delivered Orders x 100` | `DeliveryStatus = 'Late delivery'` over eligible delivered orders (`OTD % + Late % = 100%`) | `%` |
| **Average Shipping Days** | `AVG(ActualShippingDays)` | Uses `Days for shipping (real)` at order grain (labeled clearly as recorded shipping duration) | Days |
| **Average Delay** | `AVG(ActualShippingDays - ScheduledShippingDays)` | Positive values indicate days past scheduled window | Days |
| **Cancellation Rate** | `Cancelled Orders / Eligible All Orders x 100` | Distinct canceled orders (`OrderStatus` / `DeliveryStatus`); fraud policy locked on Day 1 | `%` |
| **Total Sales** | `SUM(Sales)` | Line grain (`FactOrderLine`) across valid orders | Currency |
| **Total Profit** | `SUM(OrderProfit)` *(pending Day 1 grain proof)* | Aggregated at **order grain** once `Benefit per order` vs. line profit is verified | Currency |
| **Profit per Order** | `Total Profit / Total Orders` | Order-level average across distinct orders | Currency |

### Planned SQL Script Inventory (`sql/`)

1. `01_create_database.sql` — Create `SmartSupplyChainDB`.
2. `02_create_staging.sql` — Create `stg_DataCoSupplyChain` landing table.
3. `03_data_validation.sql` — Audit nulls, duplicate `OrderItemId`s, date anomalies, negative financials.
4. `04_data_cleaning.sql` — Standardize text casing, handle nulls, derive `DelayDays`.
5. `05_create_dimensions.sql` — Build `DimDate`, `DimProduct`, `DimCustomer`, `DimGeography`, `DimShippingMode`.
6. `06_create_fact_table.sql` — Build `FactOrderLine` and `FactOrderRisk` with PKs, FKs, and indexes (`DateKey`, `GeographyKey`, `ShippingModeKey`, `RiskCategory`).
7. `07_create_kpi_views.sql` — Create `vw_DeliveryPerformance`, `vw_RegionalPerformance`, `vw_Profitability`.
8. `08_delivery_analysis.sql`, `09_profitability_analysis.sql`, `10_risk_analysis.sql` — Portfolio analytical query scripts.

---

## 12. API & Integration Architecture

> **Architectural Clarification:** Per the finalized 7-day Data Analytics & BI scope, **no custom HTTP/REST backend API (e.g., FastAPI/Flask) is implemented or planned in this phase** (listed as *Out of Scope / Future Web App*). Instead, system integration occurs through **ODBC database connectivity** and **Power BI / Excel data connectors**.

![Diagram 6: Integration & Database Communication](ARCHITECTURE_DIAGRAMS/06_integration_communication.png)

*Caption — Diagram 6: Integration pathways between Python (`SQLAlchemy`/`pyodbc`), SQL Server Express (`ODBC Driver 17/18` and `sqlcmd`), Power BI Desktop, and Excel.*

| Integration Link | Protocol / Driver | Purpose | Input / Payload | Output | Auth / Security | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Python ↔ SQL Server** | `pyodbc` + `SQLAlchemy` via ODBC Driver 17/18 | Load cleaned data, query views for EDA, write `FactOrderRisk` | SQL queries / DataFrames | DataFrames / DB rows | Windows Auth (`Trusted_Connection=yes`) + `TrustServerCertificate=yes` | **Driver Verified; Script Planned** |
| **`sqlcmd` CLI → SQL Server** | TDS / Named Pipes / TCP | Execute `01`–`10_*.sql` reproducibly | `.sql` script files | DDL/DML execution logs | Windows Integrated Auth | **CLI Verified; Scripts Planned** |
| **Power BI Desktop → SQL Server** | Native SQL Server Connector (Import Mode) | Load Star Schema tables & KPI views into PBIX data model | SQL tables & views | Compressed VertiPaq model | Windows Credentials | **Planned** |
| **Excel ← SQL Server / CSV** | ODBC / Power Query / CSV Export | Refresh `Supply_Chain_Analysis.xlsx` analytical tables | Aggregated KPI views | PivotTables & summary tabs | Local Windows Auth | **Planned** |

---

## 13. UI/UX & Application Design

The user interface is a **4-Page Interactive Power BI Desktop Control Tower** (`16:9` widescreen, `1280 x 720` reference canvas).

### Visual Design Specification (Primary Reference Mockup)

![Reference Figure 11: User-Supplied Executive Control Tower Concept Mockup](ARCHITECTURE_DIAGRAMS/references/ref_01_executive_overview_concept.png)

*Caption — Reference Figure 11: Primary visual design reference supplied by the user. All numeric metrics shown in the mockup (`98,721`, `87.4%`, etc.) are **illustrative concept placeholders only** and must not be reported as DataCo dataset findings.*

### Design System & Layout Rules

- **Color Palette:** Dark Navy (`#0D253F`) top banner & left vertical navigation sidebar; Teal (`#149A8E`) active page highlight; crisp white/light-grey card containers; semantic performance colors: Green (`On-Time / Low Risk`), Amber/Orange (`Warning / Medium Risk`), Red (`Late / High Risk`).
- **Global Controls:** Consistent `Order Date`, `Market`, `Region`, `Shipping Mode`, and `Product Category` slicers; cross-filtering enabled; custom hover tooltips; a **Reset Filters** bookmark button on every page; and **Drill-Through** from aggregate visuals to order-level inspection on Page 4.
- **Technical Adaptation Notes (Mockup vs. DataCo Reality):**
  1. *Shipping Mode Labels:* Mockup displays `Same Day / Express / Standard / Economy`; the actual Power BI build will display DataCo's verified shipping modes (e.g., `Standard Class`, `Second Class`, `First Class`, `Same Day`).
  2. *Map Callout Cards:* Native Power BI maps do not render multi-line floating HTML callout boxes over continents cleanly; we will use Power BI **Bubble/Filled Map data labels** or compact regional summary cards alongside the map.
  3. *Table Risk Badges:* Rounded `High` / `Medium` / `Low` pills in *Orders Requiring Attention* will be rendered via conditional background formatting or lightweight DAX SVG image measures.
  4. *Secondary Reference Inspiration:* User-supplied references `ref_02`–`ref_05` inspire the Page 4 *Profit vs. Risk* quadrant scatter lines, Page 3 *Region x Shipping Mode* expandable matrix, and Page 1 narrative summary/reset UX, omitting non-DataCo concepts (`Cold Storage`, `Vehicle Type`, `Driver Name`).

### 4-Page Navigation & Screen Architecture

![Diagram 10: Power BI 4-Page Navigation & User Journey](ARCHITECTURE_DIAGRAMS/10_powerbi_user_journey.png)

*Caption — Diagram 10: Navigation flow across the 4 Power BI pages, global slicers, and order-level drill-through.*

| Page | Screen Name | Core Visuals | Business Question Answered | Underlying SQL Source |
| :--- | :--- | :--- | :--- | :--- |
| **Page 1** | **Executive Overview** | 6 KPI cards with period deltas, Monthly Delivery Trend, Late % by Shipping Mode, Regional Map, *Orders Requiring Attention* table, Risk Level Donut | Overall on-time reliability, trend direction, & immediate high-risk priorities | `vw_DeliveryPerformance`, `FactOrderRisk` |
| **Page 2** | **Shipping Performance** | Late % Horizontal Bar, Actual vs. Scheduled Clustered Column, Mode Volume Column, Delivery Status Donut, Trend Line, Mode KPI Matrix | Which shipping modes drive delays vs. volume and where actual exceeds scheduled days | `FactOrderRisk`, `DimShippingMode` |
| **Page 3** | **Regional & Product Analysis** | Regional Map, Market Late % Bar, Orders by Region, Profit by Region, Category Performance Matrix, Sales vs. Profit Combo | Which geographies & categories generate profit vs. delivery bottlenecks | `vw_RegionalPerformance`, `vw_Profitability` |
| **Page 4** | **Delivery Risk & Profitability** | High/Medium/Low Risk KPI cards, Risk Donut, Risk by Mode & Region, Profit vs. Risk Scatter, Cancellation by Region, Sortable Order Priority Table | Which specific orders need intervention and how risk impacts order profitability | `FactOrderRisk`, `FactOrderLine` |

---

## 14. AI/ML & Risk-Scoring Architecture

The delivery-risk prioritization engine is structured in two strict phases so the 7-day core deadline is protected while preserving scientific rigor.

![Diagram 9: Leakage-Free Risk Scoring & Optional ML Pipeline](ARCHITECTURE_DIAGRAMS/09_risk_ml_pipeline.png)

*Caption — Diagram 9: Chronological calibration, strict pre-delivery feature allowlist (preventing target leakage), Phase 1 rule-based scoring (`0–100`), and optional Phase 2 Random Forest extension.*

### Phase 1: Rule-Based Delivery-Risk Scoring (Core Deliverable — Day 4)

- **Problem Solved:** Provides logistics managers an interpretable `0–100` priority score (`High: 70–100`, `Medium: 40–69`, `Low: 0–39`) and a deterministic `ExpectedAction` string without waiting for ML tuning.
- **Anti-Leakage & Chronological Rule:** Historical delay weights are calibrated **only on an earlier chronological period** (e.g., first 70% of order dates) and evaluated on the later period. **Excluded features:** `Days for shipping (real)`, `Delivery Status`, `shipping date (DateOrders)` post-dispatch artifacts, and `Late_delivery_risk` itself.
- **Initial Proposed Weight Budget (Max 100 Points — Subject to Day 1–3 Data Calibration):**

| Pre-Delivery Risk Factor | Proposed Max Weight | Basis in Historical Calibration Window |
| :--- | :---: | :--- |
| Shipping Mode with elevated historical late rate | `25` | Mode-level delay rate rank |
| Order Region / Market with elevated delay rate | `20` | Regional late-delivery performance |
| Scheduled Shipping Window (`Days for shipment (scheduled)`) | `20` | Tight / under-allocated transit schedules |
| Product Category delay propensity | `10` | Category-level historical lateness |
| Order characteristics (e.g., item count, discount tier, order timing) | `10` | Verified pre-dispatch order patterns |
| Additional validated operational indicators | `15` | Confirmed during Day 3 EDA |
| **Total Maximum Score** | **`100`** | Maps to `High (70–100)`, `Medium (40–69)`, `Low (0–39)` |

### Phase 2: Optional Machine Learning Extension (Day 7 Buffer Only)

- **Algorithm:** `RandomForestClassifier` (`scikit-learn`), serialized with `joblib`.
- **Target:** Binary `Late_delivery_risk` (verified against `Delivery Status` on Day 1).
- **Split & Grain Guardrail:** Grouped at **`OrderId` grain** (preventing lines of the same order appearing in both train and test) using a **strict chronological train/test split**.
- **Evaluation Plan:** Precision, Recall, F1-score, and ROC-AUC benchmarked against both a majority-class baseline and the Phase 1 rule-based scorer. *(No accuracy or AUC metrics are reported here because training has not been executed.)*

---

## 15. Security Architecture

Because this is a local analytical portfolio system processing a public benchmark dataset (`DataCo`), security focuses on **data privacy (PII minimization)**, **credential hygiene**, and **safe database connectivity**.

| Security Domain | Currently Implemented | Identified Missing / Risk | Planned / Recommended Safeguard |
| :--- | :--- | :--- | :--- |
| **PII & Data Privacy** | None in repo *(Day 0)* | Raw DataCo CSV contains customer names, emails, passwords, and street addresses | Drop all PII columns in `python/cleaning.py` *before* exporting `clean_supply_chain.csv` or loading SQL Server |
| **Repository & Secrets** | None in repo *(Day 0)* | Risk of committing raw DataCo CSVs (`>50 MB`), `.env` files, or DB passwords to public GitHub | Enforce `.gitignore` (`data/raw/*`, `data/processed/*`, `.env`, `*.bak`); use Windows Integrated Auth where possible |
| **Database Access** | Windows local `MSSQL$SQLEXPRESS` service isolation | ODBC Driver 18 fails or downgrades if TLS/cert config is mishandled | Use Windows Auth (`Trusted_Connection=yes`) + explicit `TrustServerCertificate=yes` for local Express; never hardcode SQL `sa` passwords |
| **SQL Injection** | N/A *(no app code yet)* | Dynamic string concatenation in Python ETL scripts | Use SQLAlchemy parameterized bindings and static `.sql` deployment scripts |
| **Backup & Recovery** | None configured yet | Accidental table drop during Day 2–4 iteration | Keep raw source CSV untouched in `data/raw/` and keep numbered DDL/DML scripts `01`–`10` idempotent/repeatable |

---

## 16. Deployment & Infrastructure Architecture

![Diagram 8: Deployment & Infrastructure Architecture](ARCHITECTURE_DIAGRAMS/08_deployment_architecture.png)

*Caption — Diagram 8: Verified local Windows workstation environment (`Python 3.12.7`, `MSSQL$SQLEXPRESS`, `sqlcmd v17`, `ODBC 17/18`) vs. planned GitHub publishing and out-of-scope future cloud deployment.*

- **Current Development Environment (Verified):** Single Windows workstation running `MSSQL$SQLEXPRESS`, Python `3.12.7` (Anaconda/site-packages with all required libraries verified), VS Code, Jupyter Notebook, and Git.
- **Initial Portfolio Deployment (Planned Day 7):** Local Power BI Desktop `.pbix` file backed by `SmartSupplyChainDB`, accompanied by exported dashboard screenshots, Excel workbook, PowerPoint deck, and a public GitHub repository (`smart-supply-chain-control-tower`) excluding raw data and PII.
- **Future Cloud Deployment (Out of 7-Day Scope):** Migrate `SmartSupplyChainDB` to Azure SQL Database and publish `.pbix` to Power BI Service with scheduled refresh.

---

## 17. Testing & Quality Assurance

All validation checks are **Planned** (none have been executed yet because implementation starts on Day 1). No unexecuted test will be marked passed.

| Test ID | Module / Area | Test Scenario | Expected Result | Actual Result / Evidence | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **QA-01** | Data Cleaning | Inspect raw vs. cleaned CSV column list | Zero PII columns (`Fname`, `Lname`, `Email`, `Password`, `Street`) remain | *Not yet executed* | **Planned** |
| **QA-02** | Grain & Duplicates | Count `OrderItemId` vs. distinct `OrderId` | `OrderItemId` unique in `FactOrderLine`; `OrderId` unique in `FactOrderRisk` | *Not yet executed* | **Planned** |
| **QA-03** | Financial Integrity | Compare `SUM(OrderProfit)` in `FactOrderRisk` vs. Pandas order-level sum | Zero profit inflation on multi-line orders; exact match | *Not yet executed* | **Planned** |
| **QA-04** | KPI Parity | Compare SQL views (`07_create_kpi_views.sql`) vs. Power BI DAX cards | Total Orders, OTD %, Late %, Avg Days, Cancellation %, Profit/Order match identically | *Not yet executed* | **Planned** |
| **QA-05** | Risk Scoring | Verify all eligible orders scored & mapped (`0–39`, `40–69`, `70–100`) | Zero nulls; zero post-delivery leakage features used; later-period High tier shows higher actual late % than Low tier | *Not yet executed* | **Planned** |
| **QA-06** | Dashboard UX | Toggle every slicer (`Date`, `Market`, `Region`, `Mode`, `Category`) & Reset button | All visuals cross-filter smoothly; Reset restores default state | *Not yet executed* | **Planned** |

---

## 18. Error Handling, Risks & Technical Limitations

### Confirmed Gaps & Constraints Identified During Blueprint Audit

| ID | Issue / Gap | Impact | Current Status | Resolution Plan |
| :--- | :--- | :--- | :--- | :--- |
| **GAP-01** | Raw DataCo CSV not yet present in `data/raw/` | Blocks Day 1 schema verification and actual metric generation | **Open (Day 0)** | Download from Mendeley Data (`8gx2fvg2k6/5`) on Day 1 |
| **GAP-02** | `Benefit per order` vs. `Order Profit Per Order` grain unverified | Summing an order-level profit column across order lines inflates total profit | **Open (Assumption)** | Profile multi-line orders in `01_data_profiling.ipynb` on Day 1 before choosing profit column |
| **GAP-03** | Mockup shipping mode labels (`Express`, `Economy`) differ from typical DataCo labels (`First Class`, `Second Class`, `Standard Class`, `Same Day`) | Visual confusion if mockup text is copied literally | **Identified** | Use verified DataCo categorical labels in all SQL, Python, and Power BI visuals |
| **GAP-04** | `SUSPECTED_FRAUD` vs. `Late_delivery_risk` interaction unknown until inspected | Could skew OTD % / Cancellation Rate denominators | **Open** | Cross-tab `Order Status x Delivery Status x Late_delivery_risk` on Day 1 and lock rule in `DATA_DICTIONARY.md` |
| **GAP-05** | Power BI Desktop CLI presence not verified | Needed on Day 5 for `.pbix` authoring | **Unverified** | Confirm Power BI Desktop installation prior to Day 5 |

### Operational & Data Risks

- **Historical Snapshot Limitation:** The dataset contains static historical outcomes (`2015–2018` reference period in DataCo) and **does not provide live shipment tracking**. All findings and risk scores must be presented honestly as *historical operational prioritization*.
- **ODBC Driver 18 Certificate Error:** Local `MSSQL$SQLEXPRESS` connections with ODBC 18 fail without `TrustServerCertificate=yes`; handled explicitly in `python/database.py`.

---

## 19. Development Roadmap & Project Progress

| Phase / Day | Objectives | Key Tasks | Dependencies | Status | Expected Deliverables |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Day 0: Blueprint & Env Audit** | Align scope, visual references & local tools | Inspect workspace, verify Python/SQL Express/ODBC, build Blueprint PDF & diagrams | User spec & mockups | **Completed** | `docs/PROJECT_BLUEPRINT.pdf`, 10 diagrams, `PROJECT_GLOSSARY.md` |
| **Day 1: Dataset & Cleaning** | Acquire & sanitize DataCo CSV | Download CSV, inspect 53 cols, verify grain/profit/PII, write `cleaning.py` | Day 0 | **Pending** | `clean_supply_chain.csv`, `data_quality_report.md`, `DATA_DICTIONARY.md` |
| **Day 2: SQL Server Warehouse** | Build `SmartSupplyChainDB` | Run `01`–`07` SQL scripts, load staging, build Star Schema & KPI views | Day 1 | **Pending** | Working `SmartSupplyChainDB` + `sql/` scripts |
| **Day 3: Python EDA** | Answer 5 business questions | Run `02_eda.ipynb`, analyze delivery/cancellations/profit, export charts | Day 2 | **Pending** | `02_eda.ipynb`, `assets/charts/`, `reports/findings.md` |
| **Day 4: Delivery-Risk Engine** | Score historical orders (`0–100`) | Calibrate pre-delivery weights chronologically, update `FactOrderRisk` | Day 2, Day 3 | **Pending** | `python/risk_scoring.py`, `03_risk_analysis.ipynb` |
| **Day 5: Power BI Control Tower** | Build 4-page interactive dashboard | Connect SQL Server, build Star model, author `dax_measures.dax`, design Pages 1–4 | Day 2, Day 4 | **Pending** | `powerbi/Smart_Supply_Chain.pbix`, `dax_measures.dax` |
| **Day 6: Excel, Docs & PPTX** | Package supporting deliverables | Build `Supply_Chain_Analysis.xlsx`, draft 15-slide PPTX, capture screenshots | Day 5 | **Pending** | `.xlsx`, `.pptx` draft, `README.md` |
| **Day 7: QA, Optional ML & GitHub** | Validate parity & publish portfolio | Reconcile SQL vs. Power BI KPIs, optional Random Forest if ahead, push GitHub | Day 6 | **Pending** | Verified public GitHub repo & final QA sign-off |

---

## 20. End-to-End Example Scenario

**Illustrative Scenario (Planned Workflow — Not Live Output):** *A Logistics Manager opens the Power BI Control Tower to investigate regional delivery bottlenecks and prioritize at-risk orders.*

![Diagram 7: End-to-End Operations Manager Sequence](ARCHITECTURE_DIAGRAMS/07_end_to_end_sequence.png)

*Caption — Diagram 7: Sequence of user interaction, DAX recalculation, and SQL Server-backed Star Schema querying across Page 1 and Page 4.*

1. **User Action:** Manager opens `Smart_Supply_Chain.pbix` on **Page 1 (Executive Overview)**.
2. **Initial Render:** Power BI evaluates DAX measures against the imported Star Schema (`FactOrderRisk` + `FactOrderLine`), displaying the 6 top KPI cards, Monthly Delivery Trend, Late % by Shipping Mode, Regional Map, and Risk Donut.
3. **Interactive Filtering:** Manager filters `Market = LATAM` and `Shipping Mode = Standard Class`. Single-direction relationships propagate the filter from `DimGeography` and `DimShippingMode` down to both fact tables.
4. **Backend/Engine Execution:** The DAX engine recalculates `On-Time Delivery %`, `Late Delivery %`, `Profit per Order`, and refreshes the *Orders Requiring Attention* table sorted descending by `RiskScore`.
5. **Drill-Through Triage:** Manager selects a `High` risk order (`RiskScore >= 70`) and drills through to **Page 4 (Delivery Risk & Profitability)** to inspect its `RiskCategory`, order profitability exposure, and `ExpectedAction` recommendation.

---

## 21. Important Design Decisions & Trade-Offs

| Decision | Reason | Alternatives | Pros & Cons | Reconsideration Trigger |
| :--- | :--- | :--- | :--- | :--- |
| **Separate `FactOrderLine` & `FactOrderRisk`** | Prevents inflating distinct orders or `Benefit per order` on multi-item orders | Single flat fact table with complex `SUMX(VALUES(...))` everywhere | **Pro:** Simple, accurate SQL & DAX. **Con:** One extra fact table in model | Only if Day 1 proves every row has unique `Order Id` |
| **SQL Server as Single KPI Source** | Eliminates formula drift across Python, Excel, and Power BI | Doing all transforms only in Power Query (`.pbix`) | **Pro:** Auditable, portfolio-grade SQL; reusable across tools. **Con:** Requires local SQL Express running | Never for SQL-focused Data Analyst portfolios |
| **Rule-Based Scoring Before ML** | Guarantees explainable `0–100` priority system inside 7 days | Building Random Forest on Day 2 | **Pro:** Predictable timeline, transparent weights. **Con:** Less nonlinear accuracy than ensemble ML | Day 7 optional RF extension if core is done early |
| **Chronological Calibration Window** | Prevents future outcomes leaking into earlier risk weights | Computing delay rates on entire dataset | **Pro:** Scientifically defensible, mirrors production deployment. **Con:** Slightly smaller calibration sample | None — required for portfolio credibility |
| **Strip PII Before Staging** | Protects privacy and prevents leaking sensitive fields to GitHub | Masking/hashing PII inside SQL Server | **Pro:** Zero PII exposure anywhere downstream. **Con:** Cannot display customer names (not needed for ops) | Only if authorized internal CRM lookup is added later |

---

## 22. Future Enhancements & Recommendations

1. **High Impact / Medium Effort — Supervised ML Risk Scoring:** Complete Phase 2 `RandomForestClassifier` (or LightGBM) on `OrderId`-grouped chronological splits with SHAP/feature-importance explanations surfaced in Power BI.
2. **High Impact / High Effort — Automated Refresh Pipeline:** Schedule Python ingestion + SQL Server stored procedures via Windows Task Scheduler / SQL Server Agent and publish to Power BI Service via On-Premises Data Gateway.
3. **Medium Impact / High Effort — Operational Web Control Tower:** Expose SQL Server views and ML inference via a lightweight FastAPI + React web portal for live exception triage (`Open` / `Acknowledged` / `Resolved` notes).
4. **High Impact / External Dependency — Live Carrier Tracking Integration:** Integrate carrier webhook/API feeds to replace static historical snapshots with real-time ETA predictions.

---

## 23. Project Setup & Execution Guide

### Verified Prerequisites (Already Present on This Windows Machine)

- Windows OS with **Python `3.12.7`** (`pandas`, `numpy`, `matplotlib`, `seaborn`, `sqlalchemy`, `pyodbc`, `openpyxl`, `scikit-learn`, `jupyter` verified installed).
- **Microsoft SQL Server Express (`MSSQL$SQLEXPRESS`)** running, **`sqlcmd v17`**, and **ODBC Driver 17 & 18** verified installed.
- **Git** installed (`git` CLI verified).
- **Required Manual Prerequisite:** Power BI Desktop (for opening/editing `.pbix` on Day 5) and Excel / PowerPoint.

### Planned Execution Commands *(Not Yet Verified — Scripts to Be Created in Days 1–4)*

```powershell
# 1. Initialize repository & Python environment (Day 1 - Planned)
git init
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 2. Clean raw DataCo dataset & strip PII (Day 1 - Planned)
python python/cleaning.py --input data/raw/DataCoSupplyChainDataset.csv --output data/processed/clean_supply_chain.csv

# 3. Create database, staging, star schema & KPI views on local SQLEXPRESS (Day 2 - Planned)
sqlcmd -S localhost\SQLEXPRESS -E -i sql/01_create_database.sql
sqlcmd -S localhost\SQLEXPRESS -E -d SmartSupplyChainDB -i sql/02_create_staging.sql

# 4. Run delivery-risk scoring & write FactOrderRisk (Day 4 - Planned)
python python/risk_scoring.py
```

*Common Anticipated Setup Issue:* When using `ODBC Driver 18 for SQL Server` with `localhost\SQLEXPRESS`, include `TrustServerCertificate=yes` in the connection string to avoid local self-signed SSL certificate rejection errors.

---

## 24. Glossary & Learning Guide

For the full expanded learning guide, see the companion file [`PROJECT_GLOSSARY.md`](PROJECT_GLOSSARY.md). Key terms at a glance:

- **Star Schema:** A database layout where numeric measurement tables (**Facts**) sit in the center surrounded by descriptive lookup tables (**Dimensions**) for fast, clean Power BI filtering.
- **Grain:** What a single table row represents. In DataCo, `FactOrderLine` is one *product item* per row (`OrderItemId`), whereas `FactOrderRisk` is one *order* per row (`OrderId`).
- **Target / Data Leakage:** Accidentally using future delivery results (like `Days for shipping (real)`) to predict whether an order will be late—strictly forbidden in our risk engine.
- **Chronological Split:** Dividing data strictly by date (past → future) instead of randomly shuffling rows, matching real-world forecasting.
- **DAX (Data Analysis Expressions):** Power BI's dynamic calculation language that recalculates KPIs whenever a manager clicks a filter or slicer.
- **PII (Personally Identifiable Information):** Private customer fields (names, emails, passwords, street addresses) removed before data enters SQL Server or GitHub.

---

## 25. Reference & Traceability

| Source / Artifact | Path / Identifier | Verification Status | Notes |
| :--- | :--- | :--- | :--- |
| **Workspace Directory** | `f:\data science\Smart Supply Chain & Delivery Performance Control Tower` | **Inspected (`2026-12-18`)** | Empty prior to `docs/` generation; no `.git` or application code yet |
| **Local Tooling Audit** | PowerShell environment check (`MSSQL$SQLEXPRESS`, `Python 3.12.7`, `sqlcmd v17`, ODBC 17/18) | **Verified Running / Installed** | All Python analytics packages (`pandas`, `pyodbc`, `sqlalchemy`, `sklearn`, etc.) confirmed |
| **User Blueprint Spec** | User specification prompt (`2026-12-18`) | **Primary Spec Source** | Defines 7-day scope, 4 Power BI pages, 10 SQL scripts, rule-based 0–100 scoring |
| **UI Reference Mockups** | `docs/ARCHITECTURE_DIAGRAMS/references/ref_01..05_*.png` | **Inspected (6 uploaded images)** | `ref_01` is primary Executive Overview visual specification; `ref_02..05` are layout inspirations |
| **Dataset Source** | DataCo Smart Supply Chain Dataset ([Mendeley Data `8gx2fvg2k6/5`](https://data.mendeley.com/datasets/8gx2fvg2k6/5)) | **External — Not Yet Downloaded** | Licensed under **CC BY 4.0** (attribution required in `README.md`) |
| **Editable Glossary** | `docs/PROJECT_GLOSSARY.md` | **Created (`2026-12-18`)** | Standalone beginner-friendly terminology reference |
| **Validation Audit** | `docs/BLUEPRINT_VALIDATION.md` | **Created (`2026-12-18`)** | Records diagram, PDF, and accuracy verification checks |
