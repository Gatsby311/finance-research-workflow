# Review: JPE副主编的 AI 论文工厂全流程拆解

## Source

- User-provided article text: “JPE副主编的AI论文工厂全流程拆解”
- Primary corroboration: https://ape.socialcatalystlab.org/methodology
- Reproducible materials: https://github.com/SocialCatalystLab/ape-papers
- Skills reference: https://github.com/anthropics/skills

## Adopted lessons

1. Project-level operating instructions improve continuity.
2. Numbered scripts make execution order and reproducibility visible.
3. Real data, source registration, and bounded pilots should be mandatory.
4. Generated outputs should be the source of truth for manuscript numbers.
5. Review should be staged and independent from production.
6. Reproduction and artifact-consistency checks need their own protocol.
7. Skills and MCPs should be separated: Skills teach the procedure; MCPs provide tools.

## Not adopted as evidence of quality

- Paper volume or speed as a quality metric.
- Fully autonomous approval of identification or causal claims.
- A model tournament as a substitute for code, data, and reproduction checks.

## Reason

APE's current methodology separates scientific-value judgments from reliability checks and reports widespread observable errors in its evaluated corpus. The article is therefore useful as a workflow design source, but its high-throughput claims must not be treated as validation of autonomous research.

## Repository changes

- `templates/research-project/CLAUDE.md`
- `templates/research-project/code/README.md`
- `protocols/ape-style-research-cycle.md`
- `protocols/cred-reproduction-checks.md`
- `registry/practices.yml`
- `registry/skills.yml`
