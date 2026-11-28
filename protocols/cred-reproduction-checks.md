# CRED-style research checks

Use this checklist before a result enters a paper, memo, presentation, or investment decision.

## PTI — prose/table inconsistency

- [ ] Reported coefficients, standard errors, stars, and sample sizes match generated tables.
- [ ] Text describes the correct sign, magnitude, units, and specification.
- [ ] Figure interpretation matches the plotted estimates and confidence intervals.

## PCI — paper/code inconsistency

- [ ] The code implements the model and sample described in the paper.
- [ ] Filters, controls, fixed effects, clustering, and reference periods are explicit.
- [ ] The manuscript points to the current scripts and output files.

## EXE — execution/reproduction failure

- [ ] A clean rerun completes without hidden interactive state.
- [ ] Package, software, seed, and data versions are recorded.
- [ ] Tables and figures regenerate in the expected locations.
- [ ] Failed or skipped steps are documented.

## DAT — data integrity

- [ ] Source, access date, table, fields, and transformations are recorded.
- [ ] Observation grain, keys, duplicates, missingness, units, and date coverage are checked.
- [ ] Joins report matched, unmatched, duplicate, and inflated rows.
- [ ] No simulated, fabricated, or silently substituted observations are present.

## Decision

Record each finding as `open`, `fixed`, or `accepted exception` in `decisions/decision-log.md`. Passing this checklist does not prove causal identification; it proves only that the observable research artifacts are more internally consistent and reproducible.
