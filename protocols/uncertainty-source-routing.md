# Uncertainty and source-routing protocol

## Purpose

When the agent is uncertain about an asset-pricing method, finance data definition, or coding implementation, it must consult the registered primary or practice-oriented sources before proposing code or a research decision.

This is a routing rule, not permission to copy an answer without checking assumptions.

## Source priority

1. The project's own source-registered materials and documentation.
2. The relevant domain source below.
3. Independent corroboration from another registered source.
4. Human review when sources conflict, the question is identification-sensitive, or the implementation remains uncertain.

## Domain routing

| Question | First source | Typical use |
|---|---|---|
| Reproducible finance workflows in Python/R | Tidy Finance | data wrangling, portfolio construction, reproducible finance code |
| Empirical accounting data and methods | Empirical Research in Accounting | accounting variables, data construction, empirical design |
| Python asset-pricing implementation | EAP Python Reader's Companion | returns, signals, portfolio sorts, empirical asset-pricing code |
| Open asset-pricing data and benchmarks | Open Source Asset Pricing | factors, anomalies, benchmark definitions, validation |
| Bond and fixed-income asset pricing | Open Source Bond Asset Pricing | bond factors, bond returns, fixed-income portfolio construction |

## Required uncertainty behavior

If the agent is uncertain:

1. State the uncertainty explicitly.
2. Classify it as definition, data access, code implementation, statistical method, or interpretation.
3. Search the relevant source(s).
4. Extract the exact page, section, notebook, function, or example used.
5. Compare the source's assumptions with the current project.
6. Ask for or perform a small bounded example.
7. Record the decision and source locator in provenance/.
8. Only then scale the implementation.

If no source resolves the issue, the agent must say "unresolved" and present alternatives with their tradeoffs. It must not invent a variable name, API, schema, formula, or citation.

## Conflict rule

When two sources disagree, do not silently merge them. Record:

- the conflicting definitions or implementations;
- the source and locator for each;
- the reason one is preferred, if any;
- the impact on results;
- the human decision required.

## Minimum provenance record

Each source-assisted decision should record:

- question;
- uncertainty class;
- sources consulted;
- locators;
- assumptions adopted;
- code or data affected;
- unresolved risks;
- reviewer and date.

## Scope

This protocol applies to asset pricing, accounting research, financial data work, and related coding questions. It complements the general plan-review-execute-verify and source-verification protocols.
