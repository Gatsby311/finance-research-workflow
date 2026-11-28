# Example: Incorporating eap_py

## Source

- Primary: https://iangow.github.io/eap_py/
- Related templates: https://github.com/iangow/era_pl_templates/
- Corroborating source: https://www.tidy-finance.org/
- Pipeline corroboration: https://johnmbarrios.com/barrios-skills/pipeline.html

## Candidate practice

Use self-contained Python analysis units with explicit data requirements and reproducible outputs. For finance research, prefer a small runnable example before scaling to the full dataset.

## Why it fits

- eap_py provides executable Python examples for empirical asset pricing.
- The templates expose the code, exercises, and rendering path.
- Tidy Finance independently emphasizes transparent, end-to-end finance code.
- Barrios independently emphasizes named scripts, generated outputs, and verification gates.

## Scope

Useful for empirical asset pricing, accounting, event studies, panel data, and teaching examples.

## Do not overclaim

This practice improves reproducibility and onboarding. It does not validate identification, prevent look-ahead bias, or establish that a factor is economically meaningful.

## Adoption test

1. Select one small chapter or example.
2. Run it from a clean environment.
3. Record package versions and data requirements.
4. Render the output.
5. Compare one result with the reference.
6. Record failures and assumptions.
7. Promote the practice from candidate to adopted only after the test passes.
