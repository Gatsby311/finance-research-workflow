# Project operating instructions

## Research question

- Question:
- Decision or contribution:
- Identification strategy:
- Main estimand:
- Unit of observation:
- Sample period:

## Data contract

- Raw data lives in `data/raw/` and is read-only.
- Clean data lives in `data/clean/`.
- Every source, download date, table, field, filter, and transformation must be recorded.
- Never invent, simulate, or silently substitute research data.
- Run a small schema and data pilot before scaling an extraction.

## Analysis contract

- Use the declared language and packages only.
- All operations must be written to numbered scripts; do not rely on chat-only or in-memory transformations.
- Use the project seed in `code/00_setup.py` or the equivalent language file.
- Define the observation grain and join keys before every merge.
- Report attrition, duplicates, missingness, date coverage, units, and key ranges.
- Save intermediate diagnostics, not just final tables.

## Output contract

- Tables: `results/tables/`
- Figures: `results/figures/`
- Diagnostics: `results/diagnostics/`
- Manuscript: `paper/main.tex`
- Provenance and decisions: `decisions/`

Numbers in prose and tables must come from generated result files. Do not hand-type regression coefficients or sample sizes.

## Review contract

Before a result is decision-ready:

1. Run the reproduction checks.
2. Run the data and join checks.
3. Ask an independent reviewer to inspect code, outputs, and assumptions.
4. Human researcher approves identification, economic interpretation, and limitations.

## Working style

Use Plan → Review → Execute → Verify. Keep the context small by closing a stage with saved artifacts and starting the next stage from those artifacts.
