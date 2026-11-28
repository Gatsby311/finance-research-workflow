# WRDS pilot protocol

A pilot is a bounded test, not a smaller version of an unverified production query.

## Request contract

Before running, write:

- DATA: exact products, tables, fields, and observation unit;
- JOIN: keys, link table, date-validity rule;
- MEASURE: formulas, adjustments, and units;
- AGGREGATION: firm-year, firm-month, event, or other grain;
- OUTPUT: files and fields required downstream;
- PAPER TRAIL: SQL/program, source, filters, counts, and decisions to retain.

## Pilot limits

Use a narrow date range, a few entities, and a small column set. Confirm:

- connection and access;
- table and column existence;
- expected types and units;
- intended grain and key uniqueness;
- nonempty output and plausible dates;
- missingness and basic ranges.

Stop if any check fails. Do not scale a failed pilot.
