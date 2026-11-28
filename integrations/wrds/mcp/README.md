# WRDS MCP backend

This directory documents WRDS MCP as an optional execution backend for the
WRDS Toolkit. It is intentionally workflow-first: no credentials, live queries,
account setup, or connection tests are required to use the repository.

## Boundary

- Toolkit Skills decide what data, fields, filters, identifiers, and checks are required.
- WRDS MCP provides the live connection and executes a bounded request.
- Project files remain the source of truth: save the query, metadata, outputs, and decisions locally.
- A successful MCP call is not evidence that the research design is correct.

## Lifecycle

1. Select the relevant Toolkit Skill.
2. Write the six-part request contract.
3. Ask MCP for schema/access information.
4. Review the plan and uncertainty.
5. Execute a bounded pilot.
6. Apply the WRDS quality gates.
7. Save raw output and provenance.
8. Only then scale or transform the data.

A future runtime-specific adapter may implement the configuration in
integrations/wrds/mcp/mcp.config.example.json; this repository does not assume one host or client.
