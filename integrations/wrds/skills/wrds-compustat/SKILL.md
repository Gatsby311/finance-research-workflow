---
name: wrds-compustat
description: Build reproducible Compustat extracts with standard filters, fiscal-date decisions, and duplicate checks.
---

# Compustat extraction

Use for Compustat fundamentals and firm-year or firm-quarter panels.

## Mandatory filters

Unless the research design explicitly requires otherwise, inspect and document:

`indfmt='INDL'`, `datafmt='STD'`, `popsrc='D'`, and `consol='C'`.

Do not assume a helper script applied them.

## Mandatory checks

- define whether the grain is firm-year or firm-quarter;
- inspect duplicates at the intended key;
- explain fiscal-year and announcement-date handling;
- report missingness for every analysis variable;
- retain the exact SQL and row counts;
- do not hand-type values into a manuscript.

## Output

Return a raw extract plus a metadata record and an analysis-ready file only after the pilot passes.
