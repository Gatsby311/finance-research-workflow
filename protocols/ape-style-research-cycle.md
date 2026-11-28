# Reproducible agentic research cycle

This protocol adopts the engineering lessons from Project APE without treating autonomous paper volume as evidence of research quality.

## Stage 1: Bootstrap

Create the project structure and complete the project `CLAUDE.md`. Define the question, estimand, data contract, identification strategy, tools, outputs, and human approval points.

## Stage 2: Plan

Write `initial_plan.md` with:

- research question and contribution;
- data sources and access assumptions;
- observation grain and identifiers;
- estimand and model equation;
- pre-specified robustness checks;
- expected outputs and failure conditions.

Do not execute broad changes until the plan has been reviewed.

## Stage 3: Acquire and clean

Use real, source-registered data. Run a bounded pilot first. Produce a codebook, descriptive statistics, missingness report, date coverage, and attrition table.

## Stage 4: Analyze

Run numbered scripts. Save raw inputs, analysis-ready data, model objects, diagnostics, tables, figures, and metadata. Generate manuscript fragments from outputs rather than copying values into prose.

## Stage 5: Independent review

Use a fresh context or different model/provider. Assign separate reviews for data integrity, methods, and paper consistency. The producer cannot be the sole approver.

## Stage 6: Revise

Create `revision_plan.md`, map every finding to an action, execute only approved changes, and regenerate affected outputs. Record unresolved issues in the decision log.

## Stage 7: Reproduce and release

Run the pipeline from a clean environment. Confirm that code reproduces tables and figures, prose agrees with outputs, and all external data and software versions are recorded.

## Human gate

AI may execute transformations and report diagnostics. The researcher must approve identification, causal interpretation, material exclusions, and final claims.
