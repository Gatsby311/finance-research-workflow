# Specialist agent interface

Every specialist skill or agent must declare the following interface before it is added to a project.

## Required fields

- Name and role:
- Inputs:
- Outputs:
- Required sources:
- Assumptions:
- Quality checks:
- Failure conditions:
- Escalation triggers:
- Version and owner:

## Domain output example

An asset-pricing specialist should, where relevant, expose:

- signal definition;
- portfolio formation rule;
- holding period;
- breakpoint rule;
- return measure;
- sample attrition;
- robustness checks;
- unresolved issues.

Specialists must return structured artifacts and provenance, not only chat prose. The core workflow should be able to call a new specialist without changing its stage-gate logic.
