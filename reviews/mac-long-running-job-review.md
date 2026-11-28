# macOS Long-Running Job Review

Date: 2026-11-28

## Adopted practice

The workflow now includes a Mac long-running job protocol covering AC power, lid state, tunnel checks, resumability, logs, power assertions, and completion verification.

## Safety refinement

The original experience recommended pmset disablesleep. The local macOS pmset manual inspected for this environment does not list disablesleep as a standard setting. Therefore the workflow uses caffeinate as the default process-scoped control and treats sudo pmset changes as explicit, temporary, verified exceptions.

## Why this matters

A tunnel can be connected while the host process becomes unavailable, the laptop sleeps, network state changes, or an MCP job continues remotely after the local client disappears. The workflow therefore checks both local power state and job state.
