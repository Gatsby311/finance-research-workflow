# WRDS quality checklist

Record pass/fail evidence for every item.

## Data checks

- [ ] row count is reported;
- [ ] first and last dates are plausible;
- [ ] key uniqueness matches the intended grain;
- [ ] required variables have documented missingness;
- [ ] units, adjustments, and signs are checked;
- [ ] representative rows were inspected;
- [ ] the exact query/program is saved.

## Join checks

- [ ] source and target grains are explicit;
- [ ] matched and unmatched counts are reported;
- [ ] duplicate matches are explained;
- [ ] row inflation is checked;
- [ ] date-valid links are enforced;
- [ ] attrition rows are retained or explained.

## Release rule

A dataset is analysis-ready only when all required checks pass or each exception is documented in the project decision log.
