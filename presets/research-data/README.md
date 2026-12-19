# Preset · Research, reports & papers

A complete open-source setup for teams and solo founders who run live verified research, analyze real datasets (read-only) and publish clean academic or technical reports and papers with verified BibTeX references and reproducible figures.

## What it does

- **Live verified research:** searches primary sources, verifies every citation, DOI, arXiv ID and URL live before writing a single `.bib` entry, and records the consultation date on every claim. Never invents numbers, quotes, authors or references.
- **Read-only data analysis:** analyzes CSV, Parquet, JSON, SQLite or DuckDB exports using Python, DuckDB and Polars/Pandas, keeping production databases strictly read-only and stripping personal data before reporting.
- **Reproducible charts and tables:** generates high-resolution vector (PDF/SVG) or PNG figures and clean `booktabs` LaTeX tables directly from scripts so every number can be traced back to the dataset.
- **LaTeX paper production:** compiles full papers (`.tex` + `.bib` + `.pdf`) with `latexmk`/`pdflatex`/`xelatex` or `tectonic`, checks logs for overfull boxes or broken citations, and visually inspects every rendered page with `pdftoppm`.
- **Approvals CRM integration:** tracks every research brief, dataset summary and paper from Draft to Published/Delivered.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Defines the research question, enforces source & data integrity, merges outputs and tracks CRM status | Publishes, shares or submits any paper or dataset |
| Research & sources | Live web and academic search (Crossref, arXiv, official docs), verifies DOIs/URLs and builds clean `.bib` files | Cites unverified sources or invents references |
| Data analyst | Read-only analysis on exported copies (Python, DuckDB, Polars/Pandas), generates reproducible charts and tables | Writes to production databases or exports raw personal data |
| LaTeX paper writer | Writes and compiles `.tex` + `.bib` → `.pdf`, formats `booktabs` tables and figures, runs visual page QA | Publishes, submits to journals/preprints or shares the PDF |

> **Already have Grok Bot and a team of bots?** Tell your main bot before applying this preset: it will inspect your current bots (roles, memory, skills and active routines) and advise whether it is better to **retrain the ones you already have** (preserving their memory and context) or **replace / add new ones**, waiting for your OK before changing anything.

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Data analysis & charts | Python + DuckDB + Polars/Pandas + Matplotlib/Plotly | SQLite + JupyterLab / Marimo | R + Quarto | Install Python with `uv` or system package manager (`brew` on macOS, `winget`/`scoop` on Windows, `apt` on Linux). DuckDB runs in-process on all three OSes with zero server setup. |
| Papers in LaTeX | TeX Live (`pdflatex` / `xelatex` + `latexmk` + BibLaTeX/BibTeX) | Tectonic (single lightweight binary, downloads TeX packages on demand) | Pandoc / Quarto (Markdown → LaTeX → PDF) or Typst (modern open-source alternative) | macOS: `brew install --cask mactex-no-gui` or `brew install tectonic`. Windows: MiKTeX / TeX Live or `winget`/`scoop` `tectonic`. Linux: `apt install texlive-latex-extra texlive-lang-spanish latexmk` or the static `tectonic` binary. |
| Citation & source verification | Live web search + Crossref API / arXiv API / official primary sources | Zotero (open-source reference manager, exports `.bib`) | Manual DOI / URL verification with consultation date (`urldate`) | Crossref (`api.crossref.org`) and arXiv APIs are free and need no API key on all three OSes. |
| PDF visual QA | `pdftoppm` (Poppler) to render every page as PNG and inspect layout | `pdftotext` + `pdfinfo` | Manual review in Preview / SumatraPDF / Evince | macOS: `brew install poppler`. Windows: `scoop install poppler`. Linux: `apt install poppler-utils`. |

## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for analysis, charts, LaTeX compilation, citation verification and PDF inspection. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or customer personal data in scripts, tables, `.tex` files, `.bib` files or the CRM. Secrets go to the vault. Work strictly on read-only copies and never modify production databases or original datasets.
6. **Approvals.** Nothing is sent, published, submitted to a journal/preprint server, shared externally, bought or deleted without the owner's explicit approval given in the chat or on an approval card.

## Research & data integrity rules

- **Zero hallucinated facts or citations:** every metric comes from a verified query/script on the dataset, and every external citation is checked live (HTTP 200 / Crossref / arXiv / official document) with its consultation date before writing the `.bib` entry.
- **Read-only on production data:** never run `INSERT`, `UPDATE`, `DELETE` or `DROP` on live databases; analyze exported CSV, Parquet, JSON or local DuckDB/SQLite snapshots.
- **Reproducibility:** keep the analysis script, raw-free aggregated CSV, `.tex` source, `.bib` file and compiled `.pdf` together so any figure or table can be regenerated in one command.
- **Visual QA before delivery:** compile cleanly with zero unresolved citations (`[?]`), check for `Overfull \hbox` warnings and inspect every rendered PDF page as PNG.

## Sample result

Example based on a public case: **Changuito** won **1st place in Argentina** in the **Dev3pack Global Hackathon x Solana** (November 2026). Every figure comes from the public Dev3pack leaderboard, checked live on 18 December 2026. No private metrics and no personal data.

### Aggregated findings table (sample)

| Check | Published / measured value | Public source |
|---|---|---|
| Position in Argentina | 1st in Argentina | Dev3pack leaderboard filtered by Argentina |
| Global position | 16th of 551 ranked projects from 49 countries | Dev3pack leaderboard |
| Projects from Argentina | 20 | Dev3pack leaderboard country filter |
| Winners announced | 4 December 2026 | Dev3pack leaderboard |

### Sample LaTeX + BibTeX snippet

```latex
\begin{table}[htbp]
  \centering
  \caption{Public results of Changuito in the Dev3pack Global Hackathon (November 2026).}
  \label{tab:dev3pack}
  \begin{tabular}{@{}ll@{}}
    \toprule
    Item & Published value \\
    \midrule
    Position in Argentina & 1st in Argentina \\
    Global position & 16th \\
    Ranked projects & 551 from 49 countries \\
    \bottomrule
  \end{tabular}
\end{table}
```

```bibtex
@misc{dev3pack2026argentina,
  author  = {{Dev3pack}},
  title   = {{Leaderboard} filtered by {Argentina}, {Dev3pack Global Hackathon}},
  year    = {2026},
  url     = {https://app.dev3pack.xyz/hackathon/leaderboard?country=Argentina},
  urldate = {2026-12-18}
}
```

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. If you already have bots in Grok Bot, ask your main bot to inspect them first and advise whether to retrain existing bots or create new ones.
3. Paste `bot-setup.md` and ask your main bot to set up the team (and show the plan before creating anything).
4. Paste `workflows.md` and ask it to remember the workflows.
5. Hand it your research question or anonymized dataset export and ask for a verified brief or a compiled LaTeX paper.
