# Orchestrator

Implemented by `opencode/agents/orchestrator.md` (Master Orchestrator, the
`default_agent`) plus the global protocol in `opencode/AGENTS.md`.

The orchestrator: (1) assesses scope — small task done directly, multi-file
or domain task delegated; (2) decomposes the objective and identifies task
dependencies and file ownership; (3) launches independent specialists in
parallel in a single turn; (4) tracks results, sequences dependent work,
detects conflicts, and routes verification to Tester + Code Reviewer;
(5) consolidates and reports only what was actually verified.

Entry point for users: `/orchestrate <objective>` (`opencode/commands/orchestrate.md`).
