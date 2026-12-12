# Agent context audit — 2026-12-11

## Findings

- GemArc had no root `AGENTS.md`, despite several large design and implementation documents. Agents could load the full README and broad design package when only one task domain was relevant.
- The multimedia workflow is deliberately duplicated in source and package form. `skillpack.py` generates the packaged copy, and `tests/test_skill_pack.py` checks byte parity, package-data coverage, tool registration, and MCP delivery. This duplication is intentional and must not be deleted.
- Browser vocabulary is also generated from JSON and protected by a drift test. The generated JavaScript is not a second source of truth.
- The README distinguishes actual behavior from design targets and mocked evidence. That distinction is retained in the new entrypoint.

## Change

- Add a short root entrypoint that routes agents to the current README, document registry, canonical source files, generators, and test commands.
- Add an 8 KiB unit-test budget for the root entrypoint.
- No generated skill copies, vocabulary assets, design documents, or implementation files were deleted.

## Evaluation

The A/B/C blind ablation has not been run. The verified change is an explicit task router plus a regression test for entrypoint size, not a measured task-quality improvement.
