# macOS Long-Running Job Protocol

Use this protocol for long WRDS pulls, large downloads, rendering, backtests, or MCP-connected jobs.

## Before starting

Confirm:
- the Mac is connected to AC power;
- the tunnel or remote connection is up;
- the lid remains open unless a separately verified clamshell setup is in use;
- the project has a resumable script and a log path;
- raw inputs and partial outputs are safe to preserve;
- credentials are not in prompts or logs.

Inspect without changing settings:

    pmset -g ps
    pmset -g custom
    pmset -g assertions

## Prefer process-scoped sleep prevention

For a task that must remain active, use a process-scoped assertion where appropriate:

    caffeinate -dimsu -- <command>

The flags keep the system, display, disk, and user activity assertions active for the command lifetime. Choose the smallest scope that keeps the job safe. Save stdout/stderr to a project log and use a resumable command.

Do not assume that an active MCP connection alone prevents the Mac from sleeping. Confirm the actual process and power assertions.

## If the job is already running

- keep the lid open;
- keep the Mac on AC power;
- monitor the tunnel and process;
- check logs and output timestamps;
- do not repeatedly restart a job after a timeout without checking its job ID or log.

## Machine-level settings

Do not automatically run sudo power-management commands. A machine-level setting changes behavior beyond the current project and may require administrator credentials.

If a user explicitly chooses this route:
1. inspect current settings;
2. record the exact command and intended duration;
3. apply the smallest scope;
4. verify with pmset -g custom and pmset -g assertions;
5. restore the previous setting after completion;
6. record the before/after state.

The name disablesleep is not assumed to be a portable or documented pmset setting. Treat it as version- and environment-dependent until verified locally.

## Completion

Before calling the task complete:
- confirm the process exit status;
- confirm expected output files and sizes;
- inspect the final log lines;
- confirm the tunnel or MCP job has completed;
- restore temporary power settings or terminate temporary assertions.
