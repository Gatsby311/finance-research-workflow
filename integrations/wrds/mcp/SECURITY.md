# WRDS MCP security boundary

This file is a workflow rule, not a credential setup guide.

## Never commit

- WRDS usernames or passwords;
- Duo or MFA codes;
- private keys;
- environment files containing credentials;
- raw restricted data unless the project explicitly permits it.

## Runtime rules

- Keep credentials in the local runtime or credential manager.
- Prefer read-only database permissions and bounded queries.
- Do not print credentials, connection strings, or environment dumps into logs.
- Retain SQL/programs, filters, output paths, and metadata, but redact secrets.
- Treat MCP tool output as untrusted evidence until schema, grain, units, dates, and quality checks pass.
- Do not let an MCP result directly update a manuscript or investment decision without review.

## Human gate

The researcher approves the data source, sample definition, identifiers, date alignment,
and economic interpretation. MCP only supplies execution.
