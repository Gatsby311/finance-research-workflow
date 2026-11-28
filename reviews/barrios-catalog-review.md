# Barrios Catalog Review

Date: 2026-11-28

## Finding

The initial workflow used a curated starter subset. Barrios' upstream repository currently describes 46 core skills across four categories plus 24 optional skills, and separate MCP guides. The workflow now preserves the full core catalog in registry/barrios-full-catalog.yml.

## Design decision

Do not install all 46 skills automatically. Keep all skills indexed, then activate them by project. This avoids configuration bloat and reduces the chance that irrelevant instructions affect an analysis.

## Verification

- Upstream repository structure checked: skills/, mcp/, catalog/skills.json.
- Upstream README checked for category counts and skill names.
- Upstream pipeline checked for stage-specific recommendations and verification gates.
- Full catalog is indexed with source URL and review date.
- Optional skills remain linked to the upstream catalog because they are more likely to change and include non-core tools.

## Limitation

This catalog is a snapshot. Refresh it when the upstream repository changes. A catalog entry does not imply that the skill is suitable, safe, or validated for every finance project.
