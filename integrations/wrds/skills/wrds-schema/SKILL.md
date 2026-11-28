---
name: wrds-schema
description: Discover and verify WRDS schemas, tables, columns, types, units, dates, and access before extraction.
---

# WRDS schema discovery

Use this skill whenever a request mentions a WRDS dataset or an unfamiliar table.

## Mandatory steps

1. State the database, candidate schema/table, required columns, grain, and date range.
2. Inspect the live catalog or MCP schema tools; do not rely on a catalog snapshot alone.
3. Confirm column names, types, comments/units, date coverage, and account access.
4. Identify versioned tables and explain the selected version.
5. Record the evidence in the project metadata before writing production SQL.

## Output

Return a short schema card containing:

- table and source;
- observation unit;
- key fields;
- date fields and coverage;
- units and adjustments;
- access result;
- unresolved uncertainty.
