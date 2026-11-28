# Backtest Integrity Protocol

Use for factor, signal, portfolio, and trading research.

## Before running

Record:
- information set available at each decision date;
- formation and holding periods;
- security universe;
- delisting and corporate-action treatment;
- transaction costs and turnover;
- liquidity constraints;
- benchmark and comparison period;
- train, validation, and test windows.

## Required checks

- no look-ahead variables;
- no survivorship-only universe;
- dates are aligned at the information-availability level;
- ticker/entity mapping is documented;
- corporate actions are handled consistently;
- missing observations are reported;
- transaction costs and turnover are visible;
- results are rerun with at least one reasonable alternative specification.

## Output

Save:
- raw and derived data versions;
- code and configuration;
- sample counts;
- performance statistics;
- drawdown and turnover;
- sensitivity results;
- limitations and failure cases.

A profitable backtest is not evidence of a valid strategy until these checks pass.
