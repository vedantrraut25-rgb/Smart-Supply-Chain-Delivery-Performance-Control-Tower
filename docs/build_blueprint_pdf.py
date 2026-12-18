"""Reproducible PDF builder for docs/PROJECT_BLUEPRINT.md -> docs/PROJECT_BLUEPRINT.pdf.

Uses Python-Markdown + BeautifulSoup + Playwright (headless Chrome) to render
an A4-formatted, clickable-TOC, vector-crisp System Blueprint PDF.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from bs4 import BeautifulSoup
import markdown
from playwright.sync_api import sync_playwright

DOCS_DIR = Path(__file__).resolve().parent
MD_PATH = DOCS_DIR / "PROJECT_BLUEPRINT.md"
PDF_PATH = DOCS_DIR / "PROJECT_BLUEPRINT.pdf"
TEMP_HTML_PATH = DOCS_DIR / "_blueprint_render_tmp.html"


def github_slugify(text: str) -> str:
    """Match GitHub/Markdown anchor slugification (each space -> '-', preserving '--' around '&')."""
    slug = text.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"\s", "-", slug)
    return slug


def find_browser_executable() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Neither Chrome nor Edge executable was found on this machine.")


def build_html(md_text: str) -> str:
    md_html = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists"],
    )
    soup = BeautifulSoup(md_html, "html.parser")

    # Remove initial H1 and first HR since we render a dedicated executive cover page
    first_h1 = soup.find("h1")
    if first_h1:
        first_h1.decompose()
    first_hr = soup.find("hr")
    if first_hr:
        first_hr.decompose()

    # Assign GitHub-compatible IDs to all headings so clickable TOC anchors work in PDF
    seen_slugs: dict[str, int] = {}
    heading_ids: set[str] = set()
    for tag in soup.find_all(["h2", "h3", "h4"]):
        base = github_slugify(tag.get_text())
        count = seen_slugs.get(base, 0)
        seen_slugs[base] = count + 1
        final_id = base if count == 0 else f"{base}-{count}"
        tag["id"] = final_id
        heading_ids.add(final_id)

        # Page break before major numbered sections (except Section 1 right after cover)
        if tag.name == "h2":
            txt = tag.get_text().strip()
            if re.match(r"^(2|4|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20|21|23|25)\.\s", txt):
                tag["class"] = tag.get("class", []) + ["section-break"]

    # Validate internal #anchor links so TOC links are guaranteed clickable
    broken_anchors = [
        a["href"]
        for a in soup.find_all("a", href=True)
        if a["href"].startswith("#") and a["href"][1:] not in heading_ids
    ]
    if broken_anchors:
        raise ValueError(f"Broken internal TOC anchor(s) detected: {broken_anchors}")

    # Style badges like Planned, Verified, Not Implemented, Optional
    for strong in soup.find_all("strong"):
        txt = strong.get_text().strip()
        lower = txt.lower()
        if any(k in lower for k in ["verified", "completed"]):
            strong["class"] = ["badge", "badge-green"]
        elif any(k in lower for k in ["planned", "pending", "open", "identified", "optional", "proposed"]):
            strong["class"] = ["badge", "badge-amber"]
        elif any(k in lower for k in ["not implemented", "unverified", "not yet"]):
            strong["class"] = ["badge", "badge-red"]

    # Wrap images with clean figure containers and ensure crisp scaling
    wide_landscape_keys = ("05_database_erd", "ref_01_executive_overview")
    for img in soup.find_all("img"):
        src = img.get("src", "")
        img_path = (DOCS_DIR / src).resolve()
        if not img_path.exists():
            raise FileNotFoundError(f"Missing image referenced in markdown: {img_path}")
        img["src"] = img_path.as_uri()

        parent = img.parent
        caption_p = parent.find_next_sibling("p") if parent and parent.name == "p" else None
        is_caption = bool(caption_p and caption_p.find("em") and caption_p.get_text().strip().startswith("Caption"))

        fig = soup.new_tag("figure")
        is_wide = any(k in src for k in wide_landscape_keys)
        fig["class"] = "diagram-figure wide-figure" if is_wide else "diagram-figure"
        img.wrap(fig)
        if parent and parent.name == "p" and not parent.get_text(strip=True):
            parent.replace_with(fig)
        if is_caption and caption_p:
            cap_inner = soup.new_tag("figcaption")
            for child in list(caption_p.contents):
                cap_inner.append(child)
            fig.append(cap_inner)
            caption_p.decompose()

    body_html = str(soup)

    cover_html = """
    <section class="cover-page">
      <div class="cover-top-band">
        <div class="cover-eyebrow">SYSTEM ARCHITECTURE &amp; TECHNICAL DESIGN SPECIFICATION</div>
        <h1 class="cover-title">Smart Supply Chain &amp; Delivery Performance Control Tower</h1>
        <p class="cover-subtitle">
          End-to-End Logistics Performance Analytics, KPI Governance, SQL Star-Schema Warehouse,
          and Order-Level Delivery-Risk Prioritization Blueprint
        </p>
      </div>

      <div class="cover-body">
        <div class="cover-status-pill">
          STATUS: PRE-IMPLEMENTATION BLUEPRINT (DAY 0) &bull; VERSION 1.0.0
        </div>

        <table class="cover-meta-table">
          <tbody>
            <tr><th>Document Title</th><td>Project Blueprint &amp; System Design Document</td></tr>
            <tr><th>Project Category</th><td>Data Analytics &amp; Business Intelligence (7-Day Portfolio)</td></tr>
            <tr><th>Preparation Date</th><td>2026-12-18</td></tr>
            <tr><th>Target Platform</th><td>Microsoft Windows (Local Analytical Workstation)</td></tr>
            <tr><th>Core Stack</th><td>Microsoft SQL Server Express &bull; Python 3.12 &bull; Power BI Desktop &bull; Excel &bull; PowerPoint &bull; GitHub</td></tr>
            <tr><th>Target Dataset</th><td>DataCo Smart Supply Chain Dataset (Mendeley Data, CC BY 4.0 &mdash; Pending Download)</td></tr>
            <tr><th>Workspace Path</th><td><code>f:\\data science\\Smart Supply Chain &amp; Delivery Performance Control Tower</code></td></tr>
            <tr><th>Verification Note</th><td>Workspace initially empty; local Python 3.12.7, MSSQL$SQLEXPRESS, sqlcmd v17, and ODBC 17/18 verified installed.</td></tr>
          </tbody>
        </table>

        <div class="cover-callout">
          <strong>Accuracy &amp; Scope Notice:</strong> This blueprint strictly separates <em>verified local prerequisites</em>
          from <em>planned implementation components</em>. No application code, SQL databases, or Power BI dashboards have
          been executed yet; no evaluation metrics or dataset results are fabricated.
        </div>
      </div>

      <div class="cover-footer-bar">
        Prepared by Senior Software Architect &amp; Technical Documentation Lead &nbsp;|&nbsp; Single Source of Truth Reference
      </div>
    </section>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Project Blueprint &amp; System Design Document</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 20mm 15mm 18mm 15mm;
  }}
  * {{
    box-sizing: border-box;
  }}
  body {{
    font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.5;
    color: #1E293B;
    margin: 0;
    padding: 0;
  }}

  /* Cover Page (fits cleanly inside A4 margins without colliding with header/footer) */
  .cover-page {{
    width: 100%;
    height: 254mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    break-after: page;
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    overflow: hidden;
  }}
  .cover-top-band {{
    background: linear-gradient(135deg, #0D253F 0%, #163B63 70%, #149A8E 100%);
    color: #FFFFFF;
    padding: 18mm 14mm 14mm 14mm;
  }}
  .cover-eyebrow {{
    font-size: 8.5pt;
    font-weight: 700;
    letter-spacing: 1.6px;
    color: #7CE8DC;
    margin-bottom: 10px;
  }}
  .cover-title {{
    font-size: 23pt;
    line-height: 1.18;
    margin: 0 0 12px 0;
    font-weight: 700;
    color: #FFFFFF;
  }}
  .cover-subtitle {{
    font-size: 10.5pt;
    line-height: 1.45;
    color: #E2E8F0;
    margin: 0;
    max-width: 95%;
  }}
  .cover-body {{
    padding: 10mm 14mm;
    flex: 1;
  }}
  .cover-status-pill {{
    display: inline-block;
    background: #FEF3C7;
    color: #92400E;
    border: 1px solid #F59E0B;
    font-size: 8.5pt;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 14px;
  }}
  .cover-meta-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    font-size: 8.8pt;
  }}
  .cover-meta-table th {{
    width: 28%;
    text-align: left;
    background: #F1F5F9;
    color: #0D253F;
    padding: 7px 9px;
    border: 1px solid #CBD5E1;
    font-weight: 600;
  }}
  .cover-meta-table td {{
    padding: 7px 9px;
    border: 1px solid #CBD5E1;
    color: #1E293B;
  }}
  .cover-callout {{
    background: #F0F9FF;
    border-left: 4px solid #0D253F;
    padding: 10px 13px;
    font-size: 8.8pt;
    color: #0F172A;
    border-radius: 0 6px 6px 0;
  }}
  .cover-footer-bar {{
    background: #0D253F;
    color: #CBD5E1;
    font-size: 8.2pt;
    text-align: center;
    padding: 8px 14mm;
  }}

  /* Headings & Sections */
  h2 {{
    font-size: 14.5pt;
    color: #0D253F;
    border-bottom: 2px solid #149A8E;
    padding-bottom: 4px;
    margin-top: 18px;
    margin-bottom: 10px;
    break-after: avoid;
    page-break-after: avoid;
  }}
  h2.section-break {{
    page-break-before: always;
    break-before: page;
    margin-top: 0;
  }}
  h3 {{
    font-size: 11pt;
    color: #163B63;
    margin-top: 14px;
    margin-bottom: 6px;
    break-after: avoid;
    page-break-after: avoid;
  }}
  p {{
    margin: 0 0 8px 0;
  }}
  ul, ol {{
    margin: 4px 0 10px 0;
    padding-left: 20px;
  }}
  li {{
    margin-bottom: 3px;
  }}
  a {{
    color: #0F4C81;
    text-decoration: none;
  }}
  a:hover {{
    text-decoration: underline;
  }}
  hr {{
    border: none;
    border-top: 1px solid #E2E8F0;
    margin: 12px 0;
  }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 14px 0;
    font-size: 8.2pt;
    table-layout: auto;
  }}
  th {{
    background: #0D253F;
    color: #FFFFFF;
    text-align: left;
    padding: 6px 7px;
    border: 1px solid #0D253F;
    font-weight: 600;
    white-space: nowrap;
  }}
  td {{
    padding: 5px 7px;
    border: 1px solid #CBD5E1;
    vertical-align: top;
    word-break: normal;
    overflow-wrap: break-word;
  }}
  td code {{
    overflow-wrap: anywhere;
  }}
  tbody tr:nth-child(even) {{
    background: #F8FAFC;
  }}
  tr {{
    break-inside: avoid;
    page-break-inside: avoid;
  }}

  /* Code & Blockquotes */
  code {{
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 8.1pt;
    background: #F1F5F9;
    color: #0F172A;
    padding: 1px 4px;
    border-radius: 3px;
  }}
  pre {{
    background: #0F172A;
    color: #F8FAFC;
    padding: 10px 12px;
    border-radius: 6px;
    font-size: 8pt;
    line-height: 1.45;
    overflow-x: hidden;
    white-space: pre-wrap;
    word-break: break-word;
    break-inside: avoid;
    page-break-inside: avoid;
    margin: 8px 0 12px 0;
  }}
  pre code {{
    background: transparent;
    color: inherit;
    padding: 0;
  }}
  blockquote {{
    background: #F0FDF9;
    border-left: 4px solid #149A8E;
    margin: 8px 0 12px 0;
    padding: 8px 12px;
    color: #0F172A;
    break-inside: avoid;
    page-break-inside: avoid;
  }}

  /* Status Badges */
  .badge {{
    display: inline-block;
    padding: 1px 6px;
    border-radius: 4px;
    font-size: 7.6pt;
    font-weight: 700;
    white-space: nowrap;
  }}
  .badge-green {{
    background: #DCFCE7;
    color: #166534;
  }}
  .badge-amber {{
    background: #FEF3C7;
    color: #92400E;
  }}
  .badge-red {{
    background: #FEE2E2;
    color: #991B1B;
  }}

  /* Figures & Diagrams */
  figure.diagram-figure {{
    margin: 10px 0 14px 0;
    padding: 8px;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    background: #FFFFFF;
    text-align: center;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  figure.diagram-figure img {{
    max-width: 100%;
    max-height: 195mm;
    width: auto;
    height: auto;
    display: block;
    margin: 0 auto;
  }}
  figure.wide-figure img {{
    max-height: 215mm;
  }}
  figure.diagram-figure figcaption {{
    margin-top: 6px;
    font-size: 8.2pt;
    color: #475569;
    text-align: left;
    border-top: 1px solid #E2E8F0;
    padding-top: 5px;
  }}
</style>
</head>
<body>
{cover_html}
<main class="doc-content">
{body_html}
</main>
</body>
</html>"""


def main() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    html = build_html(md_text)
    TEMP_HTML_PATH.write_text(html, encoding="utf-8")

    header_tpl = """
    <div style="width:100%; font-family:'Segoe UI',Arial,sans-serif; font-size:7.5pt; color:#64748B;
                border-bottom:1px solid #CBD5E1; padding:0 15mm 4px 15mm; display:flex; justify-content:space-between;">
      <span>Smart Supply Chain &amp; Delivery Performance Control Tower</span>
      <span>Project Blueprint &amp; System Design (v1.0.0)</span>
    </div>"""
    footer_tpl = """
    <div style="width:100%; font-family:'Segoe UI',Arial,sans-serif; font-size:7.5pt; color:#64748B;
                border-top:1px solid #CBD5E1; padding:4px 15mm 0 15mm; display:flex; justify-content:space-between;">
      <span>Status: Day 0 Pre-Implementation Blueprint | Accuracy-Audited</span>
      <span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
    </div>"""

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path=find_browser_executable(),
                headless=True,
            )
            page = browser.new_page()
            page.goto(TEMP_HTML_PATH.as_uri(), wait_until="networkidle")
            page.pdf(
                path=str(PDF_PATH),
                format="A4",
                print_background=True,
                display_header_footer=True,
                header_template=header_tpl,
                footer_template=footer_tpl,
                margin={"top": "20mm", "bottom": "18mm", "left": "15mm", "right": "15mm"},
                prefer_css_page_size=True,
            )
            browser.close()
    finally:
        if TEMP_HTML_PATH.exists():
            TEMP_HTML_PATH.unlink()

    print(f"Generated PDF: {PDF_PATH} ({PDF_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
