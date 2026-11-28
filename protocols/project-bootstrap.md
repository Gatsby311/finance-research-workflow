# Project Bootstrap Protocol

Use this protocol for every new research project.

## 1. Create a clean project

Start from templates/research-project. Do not mix unrelated projects in one directory.

## 2. Define the question

Complete PROJECT_BRIEF.md with:
- research question and decision;
- academic or investment mode;
- unit of observation;
- expected contribution or decision value;
- data sources;
- key identifiers;
- main method;
- known risks.

## 3. Select skills by stage

Load only the skills needed for the current stage:
- ideation and literature;
- data access and construction;
- estimation or valuation;
- visualization;
- writing and review.

Record selected skills in the project README or DECISIONS.md.

## 4. Select data connections

Use MCP only when live or licensed data access is required. Save every extraction to data/raw or the project equivalent. Never put credentials in prompts or committed files.

## 5. Pass the idea gate

Before expensive data work, complete protocols/idea-gate.md.

## 6. Plan and review

Write the six-part plan:
DATA, JOIN, MEASURE, AGGREGATION, OUTPUT, PAPER TRAIL.
Review it before execution.

## 7. Execute and validate

Keep raw data immutable. Record attrition, schema checks, assumptions, and output paths. Run independent verification before any conclusion enters a memo or paper.

## 8. Close the session

Update current state, decisions, sources, next actions, technical notes, and session summary. The project must be resumable from files alone.
