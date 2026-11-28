# WRDS MCP routing protocol

## Route by task

| Request | Toolkit first | MCP role |
|---|---|---|
| Unfamiliar dataset | wrds-schema, wrds-catalog | inspect live schema and access |
| Compustat fundamentals | wrds-compustat | bounded SQL extraction |
| CRSP returns | domain skill plus wrds-linking | bounded SQL extraction |
| CCM or cross-database merge | wrds-linking | retrieve link fields and sample |
| TAQ/SAS job | wrds-schema plus TAQ skill | submit and monitor the separate route |

## Request contract

Every MCP request must state:

- DATA: product, table, fields, and observation unit;
- JOIN: identifiers, link table, and date-validity rule;
- MEASURE: formula, units, and adjustments;
- AGGREGATION: target grain;
- OUTPUT: raw and derived output paths;
- PAPER TRAIL: SQL/program, filters, counts, decisions, and uncertainty.

## Prohibited shortcuts

- Do not use a visible catalog relation as proof of access.
- Do not scale before a bounded pilot passes.
- Do not infer filters from a helper name.
- Do not allow MCP to choose an identification strategy.
- Do not treat a successful query as a validated dataset.

## Handoff

MCP output is handed back to the Toolkit quality gates. The project is not
analysis-ready until the data, join, provenance, and CRED-style checks are recorded.
