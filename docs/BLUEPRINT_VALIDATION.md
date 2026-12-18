# Blueprint Validation & Accuracy Audit Record

**Document:** Validation Record for `docs/PROJECT_BLUEPRINT.pdf` (`v1.0.0`)  
**Audit Date:** `2026-12-18`  
**Workspace Inspected:** `f:\data science\Smart Supply Chain & Delivery Performance Control Tower`

---

## 1. Investigation & Verification Checks Performed

| Check ID | Scope | Method / Evidence | Outcome |
| :--- | :--- | :--- | :--- |
| **VAL-01** | Workspace Directory & Git State | Inspected `f:\data science\Smart Supply Chain & Delivery Performance Control Tower` via PowerShell (`Get-ChildItem -Force`, `git status`) | **Verified Empty:** `0` pre-existing code/data files; `.git` not yet initialized. Only `docs/` documentation & diagram artifacts were created. |
| **VAL-02** | Python Runtime & Libraries | Executed `python --version` and `importlib.util.find_spec(...)` | **Verified Installed:** `Python 3.12.7` with `pandas`, `numpy`, `matplotlib`, `seaborn`, `sqlalchemy`, `pyodbc`, `openpyxl`, `sklearn`, `jupyter` all present. |
| **VAL-03** | SQL Server & ODBC Drivers | Inspected Windows services (`Get-Service *SQL*`), `sqlcmd -?`, and `Get-OdbcDriver -Name "*SQL*"` | **Verified Running / Installed:** `MSSQL$SQLEXPRESS` Running, `sqlcmd v17.0.1000.7`, `ODBC Driver 17` and `ODBC Driver 18 for SQL Server`. |
| **VAL-04** | Diagram Source & Image Rendering | Rendered all 10 `.mmd` files in `docs/ARCHITECTURE_DIAGRAMS/` using Mermaid v11 in headless Chrome to `.svg` and `@2x .png`; inspected `01` & `05` PNGs directly | **Passed:** All 10 diagrams compiled without syntax errors and rendered at natural `viewBox` scale; `01`, `03`, `04`, and `06` were refactored to vertical `TB` layouts for crisp A4 legibility. |
| **VAL-05** | Internal TOC Anchor Verification | Programmatic check inside `docs/build_blueprint_pdf.py` asserting every `#anchor` link in the TOC resolves to a generated heading `id` | **Passed:** `0` broken internal anchor links across all 25 sections. |
| **VAL-06** | PDF Page-by-Page Visual Inspection | Rendered `docs/PROJECT_BLUEPRINT.pdf` (35 A4 pages, `3,301,532` bytes) and inspected all 35 pages visually | **Passed (After Polish Pass):** Fixed Cover Page margin containment, Markdown list spacing in Section 3, raw LaTeX arrows in Sections 12 & 24, and mid-word table cell wrapping (`Planned`, `Pending`, `Currency`). |
| **VAL-07** | Implementation-vs-Plan Separation | Audited all 25 sections against observed workspace state | **Passed:** Every SQL script, Python module, Power BI `.pbix`, Excel, PowerPoint, and optional ML item is explicitly labeled `Planned` / `Proposed` / `Not Implemented`. Zero fabricated metrics or test results. |

---

## 2. Confirmed Project Gaps & Unresolved Uncertainties

These items cannot be verified from the workspace at Day 0 and **must be checked during Days 1–5**:

1. **Raw Dataset Not Yet Downloaded (`GAP-01`):** `DataCoSupplyChainDataset.csv` from Mendeley Data (`8gx2fvg2k6/5`, CC BY 4.0) is not yet in `data/raw/`. Exact column names, encoding (`utf-8` vs `latin1`), and null counts remain **Unverified** until Day 1 profiling.
2. **Financial Grain Verification (`GAP-02`):** Whether `Benefit per order` / `Order Profit Per Order` repeats identically across multi-item lines of the same `Order Id` is an **Assumption Requiring Confirmation** on Day 1 (`01_data_profiling.ipynb`).
3. **Mockup vs. Dataset Label Alignment (`GAP-03`):** User reference mockup `ref_01_executive_overview_concept.png` shows `Same Day / Express / Standard / Economy` and illustrative numbers (`98,721`, `87.4%`). Actual DataCo shipping modes (expected: `Standard Class`, `Second Class`, `First Class`, `Same Day`) and live dataset metrics will replace all mockup placeholders.
4. **Cancellation & Fraud Denominator Rule (`GAP-04`):** Exact cross-tabulation between `Order Status` (`SUSPECTED_FRAUD`, `CANCELED`) and `Delivery Status` (`Shipping canceled`) must be inspected on Day 1 before locking `07_create_kpi_views.sql`.
5. **Power BI Desktop Installation (`GAP-05`):** Power BI Desktop, Microsoft Excel, and Microsoft PowerPoint were not verified via CLI (`Unable to verify`); confirm installed before Day 5.
6. **Rule-Based Weight Calibration:** The `0–100` scoring weights (`25 + 20 + 20 + 10 + 10 + 15`) are **Initial Proposed Weights** and must be calibrated chronologically on earlier-period data during Day 4.

---

## 3. Generated Documentation Inventory

- `docs/PROJECT_BLUEPRINT.pdf` — Final 35-page A4 System Blueprint & Design PDF
- `docs/PROJECT_BLUEPRINT.md` — Complete editable Markdown source (25 sections)
- `docs/PROJECT_GLOSSARY.md` — Standalone beginner-friendly technical glossary
- `docs/build_blueprint_pdf.py` — Reproducible Python/Playwright PDF generator
- `docs/ARCHITECTURE_DIAGRAMS/` — 10 Mermaid `.mmd` sources, `.svg`, and `.png` renders (`01`–`10`) + `references/ref_01`–`ref_05`
- `docs/BLUEPRINT_VALIDATION.md` — This verification and audit log
