# WRDS local adapter

This adapter turns WRDS research knowledge into a project-independent local layer.

It separates:

- **Toolkit / Skills**: table knowledge, identifier rules, filters, pilot design, and quality gates.
- **WRDS MCP**: the execution backend that connects to WRDS and runs bounded queries.
- **Project outputs**: raw extracts, metadata, SQL, and analysis-ready Parquet/DuckDB files.

## Required workflow

1. Write the six-part request: DATA, JOIN, MEASURE, AGGREGATION, OUTPUT, PAPER TRAIL.
2. Use `wrds-schema` and `wrds-catalog` before writing production SQL.
3. Run a small pilot before scaling.
4. Run the quality checks in `protocols/wrds-quality-check.md`.
5. Save SQL, filters, row counts, dates, nulls, and join diagnostics.
6. Export raw data first; transform into local Parquet/DuckDB only after the pilot passes.

Credentials are user-managed and must remain outside this repository. See `SOURCE.md`.
