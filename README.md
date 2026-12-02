# Finance Research Workflow

A modular, source-verified workflow for agentic finance research.

## Goal and responsibility boundary

This project is designed around a simple principle:

> Humans own the first mile and the last mile; agents operate the bounded middle.

Humans define the question, standards, rules, and authority. Agents perform bounded research work. Humans validate, interpret, and certify the final result.

- First mile: humans define what to investigate, what a good and correct output means, and which rules and constraints apply.
- Bounded middle: agents search, code, compare, debate, execute, and produce inspectable research artifacts within the approved scope.
- Last mile: humans validate, verify, interpret, and certify whether the result answers the original question and is ready to communicate or act upon.

See the full [Human–Agent Responsibility Description](protocols/human-agent-responsibility.md).

## What this repository does

This repository turns research practices into a maintainable system of:

- workflows and stage gates;
- reusable skills;
- optional MCP data connections;
- source and practice registries;
- validation templates;
- small, reproducible examples.

## Start here

- [Workflow](WORKFLOW.md)
- [Human–Agent Responsibility Description](protocols/human-agent-responsibility.md)
- [Contributing and extension rules](CONTRIBUTING.md)
- [Plan → review → execute → verify](protocols/plan-review-execute-verify.md)
- [Source verification](protocols/source-verification.md)
- [Uncertainty and source routing](protocols/uncertainty-source-routing.md)
- [Agent debate](protocols/agent-debate.md)
- [Delegation and escalation](protocols/delegation-and-escalation.md)
- [APE-style research cycle](protocols/ape-style-research-cycle.md)
- [CRED-style reproduction checks](protocols/cred-reproduction-checks.md)
- [Sources](registry/sources.yml)
- [Practices](registry/practices.yml)
- [Skills](registry/skills.yml)
- [MCPs](registry/mcps.yml)
- [eap_py integration example](examples/eap_py-integration.md)
- [Research project template](templates/research-project/CLAUDE.md)

## Design principle

AI lowers the cost of producing analysis. It does not remove the cost of validating analysis. Every adopted practice therefore needs a source, scope, limitation, and test.

## Status

This is an initial, extensible foundation. New skills, MCPs, and practices should enter as candidates and become adopted only after a small verification test.
