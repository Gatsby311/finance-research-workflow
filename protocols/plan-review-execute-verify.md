# Plan → Review → Execute → Verify

## Plan

State:
- question and decision;
- data and source scope;
- unit of observation;
- joins and identifiers;
- measures and filters;
- aggregation or model;
- expected files and outputs;
- risks and unknowns.

## Review

Check:
- Does the plan answer the intended question?
- Are all paths, variables, keys, and time windows real?
- Is the scope bounded?
- What assumptions need human approval?
- Is the output reversible?

## Execute

Use scripts, not chat-only calculations. Preserve raw inputs. Write derived data and outputs to named locations. Print row counts and key diagnostics.

## Verify

Perform:
- data and schema checks;
- sample and attrition checks;
- one independent rerun or hand calculation;
- two domain sanity checks;
- fresh-context or second-agent review;
- diff review of changed files.

Do not call a task complete until the verification findings are resolved or explicitly accepted.
