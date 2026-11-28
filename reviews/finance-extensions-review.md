# Finance Extensions Review

Date: 2026-11-28

## Barrios humanizers

Added econ-humanizer and econ-humanizer-plus as candidate skills. They should be used after substantive research content is correct. They improve prose style and reduce AI-like patterns; they do not verify facts, citations, calculations, identification, or economic meaning.

## yfinance

The submitted SkillsMP page describes yfinance as a free Yahoo Finance interface for US, Hong Kong, and Canadian stocks, ETFs, indices, FX, options, company information, financial statements, and selected holder or insider data. It also warns about rate limits, minute-data limits, ticker formatting, adjustment settings, and shallower coverage than specialist sources.

## Adoption decision

Register yfinance as a candidate skill/data source, not as an MCP and not as a full WRDS replacement.

Use it for exploration, prototyping, small examples, and cross-checks. Use WRDS or another documented licensed source when the project needs Compustat, CRSP, TRACE, TAQ, stable identifiers, or publication-grade archival panels.

## Required validation

Before adopting yfinance for a project:
- compare a sample against an independent source;
- document ticker, adjustment, timezone, retrieval date, and missingness;
- preserve the raw download and transformation script;
- test the exact historical window required by the research question.
