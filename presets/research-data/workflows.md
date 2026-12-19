# Workflows · Research, data & LaTeX papers

> Paste into your main bot's chat: "Remember these workflows for the Research, data & LaTeX papers team."

## 1. Scope & existing-team check

1. I state the research question, dataset (if any), target audience and desired output (executive brief, technical report or LaTeX paper).
2. If I already have bots in Grok Bot, Main bot checks whether to retrain existing ones or use this team, and confirms the plan with me.
3. Main bot registers the deliverable in the approvals CRM as **Draft** (if connected).
4. I approve the scope.

## 2. Live research & citation verification

1. Research & sources searches primary sources live (Crossref, arXiv, official documentation, standards bodies).
2. For every candidate reference, it verifies title, authors, year, DOI or canonical URL (HTTP 200) and records the exact consultation date.
3. It outputs a verified `referencias.bib` and a short evidence note linking each claim to its source.
4. Any claim without a live verifiable source is flagged and left out until verified.

## 3. Read-only data analysis & reproducible figures

1. Data analyst works exclusively on a read-only exported copy (CSV, Parquet, SQLite or DuckDB) — never mutating production databases.
2. It strips all personal data (customer names, emails, phones, addresses, payment details) before aggregating.
3. It runs a reproducible Python/DuckDB/Polars script to compute metrics, confidence/sample notes and tables.
4. It exports clean vector (PDF/SVG) or 300 DPI PNG figures with readable typography, high contrast and exact source/period footnotes.

## 4. LaTeX paper drafting & compilation

1. LaTeX paper writer structures the paper (`.tex`): title, author/affiliation, abstract, methodology, results with `booktabs` tables and reproducible figures, discussion, actionable recommendations and verified bibliography (`.bib`).
2. It compiles the paper using the owner's installed open-source engine in priority order:
   - 1st: `latexmk -pdf` (TeX Live `pdflatex` / `xelatex` + `bibtex` / `biber`)
   - 2nd: `tectonic paper.tex` (single binary, auto-resolves BibTeX and packages)
   - 3rd: `pandoc` / `quarto` or `typst`
3. It checks the compiler log for errors, undefined references (`??`), missing citations (`[?]`) and `Overfull \hbox` warnings.

## 5. Visual QA & grammar review

1. LaTeX paper writer renders every PDF page to PNG with `pdftoppm -png -r 150`.
2. It visually inspects every page: margins, accents/diacritics, table alignment, figure legibility and page breaks.
3. It runs a full grammar, spelling and punctuation check in the paper's language (in Spanish: opening/closing `¿?` and `¡!`, tildes, agreement).
4. Main bot updates the CRM status to **In review** and delivers the `.tex`, `.bib`, compiled `.pdf` and page-1 preview image.

## 6. Approval & delivery

1. I review the compiled PDF and request edits if needed.
2. Once I approve, CRM status changes to **Approved**, and only after my explicit instruction is it shared or published (**Published / Delivered**).

## Optional routines

- **Weekly data digest:** run the read-only aggregation script on fresh exports and flag significant metric shifts.
- **Monthly source audit:** re-check URLs in active `.bib` files to detect dead links or updated standard versions.

## Example requests

- "Analyze this anonymized WooCommerce CSV export in DuckDB and compile a technical paper in LaTeX with charts and verified references."
- "Research [FILL: topic] using live primary sources, verify every DOI/URL and give me a clean `referencias.bib` plus a 4-page LaTeX report."
- "Turn our verified Q4 conversion study into a clean Spanish LaTeX paper (`.tex` + `.bib` + `.pdf`) with `booktabs` tables and a Matplotlib figure."
- "Review my existing `.tex` paper for overfull boxes, unverified citations and formatting issues, then recompile to PDF."
