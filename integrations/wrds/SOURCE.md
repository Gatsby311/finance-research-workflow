# Source and boundary

Primary source: [claude-wrds-public](https://github.com/piotrek-orlowski/claude-wrds-public).

This adapter preserves the reusable ideas from the source while keeping the local workflow provider-neutral:

- schema and catalog discovery before extraction;
- domain-specific skills loaded only when needed;
- PostgreSQL and TAQ/SAS as separate execution routes;
- bounded pilot before full extraction;
- retained query/program, output path, filters, and validation evidence.

The source repository is a dated knowledge snapshot. Table availability, versions, subscriptions, and access rights must be checked against the live WRDS account for every new project.

This repository does not store WRDS credentials. Configure credentials in the execution environment (for example `~/.pg_service.conf`, `~/.pgpass`, or an MCP server environment) and never commit them.
