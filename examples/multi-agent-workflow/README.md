# Multi-agent workflow example

A dependent chain where each stage consumes the previous stage's output:

1. **Codebase Explorer** maps the repo and reports exact symbols/files.
2. **Software Architect** turns the map + your objective into a short plan
   (API contracts, file ownership, task order).
3. Specialists implement in parallel where independent, sequentially where
   dependent — instructions and shared facts are written to workspace files
   (e.g. `notes/shared-context.md`) instead of bloating every agent's context.
4. **Tester** runs the test suite; failures go back to the owning specialist
   (same session, direct follow-up) rather than the orchestrator relaying.
5. **Code Reviewer** checks the final diff; the orchestrator consolidates and
   reports what was implemented, tested, or left partial.

Per-agent private history stays in each session; the shared plan lives in
files everyone can read. That separation is the whole trick — copy it into
`templates/workflows/` and adapt for your project.
