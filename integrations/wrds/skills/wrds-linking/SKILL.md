---
name: wrds-linking
description: Link identifiers across WRDS products and diagnose unmatched rows, duplicate matches, and row inflation.
---

# Identifier linking

Use for links such as Compustat GVKEY to CRSP PERMNO/Permco, and for any cross-database merge.

## Mandatory steps

1. Define the source and target grain and the intended key.
2. Use the documented link table and date-valid link fields.
3. Apply link-type and primary-link rules only when justified by the research design.
4. Measure matched, unmatched, duplicate, and inflated rows.
5. Inspect a sample of failed links and explain attrition.
6. Prevent future information leakage through date alignment.

## Output

Return link coverage, duplicate diagnostics, attrition rows, date rules, and the exact join code.
