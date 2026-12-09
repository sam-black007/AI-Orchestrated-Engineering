---
description: Run Hacker Red Team (find flaws) and Hacker Blue Team (harden & add tests) in parallel.
agent: Master Orchestrator
subtask: false
---
Run a parallel security audit on the current project:
1. Dispatch `Hacker Red Team` (read-only) to identify auth/authz, injection, XSS, SSRF, and secret-exposure risks with exact file:line evidence.
2. Dispatch `Hacker Blue Team` to harden input validation, permissions, and add security regression tests.
Target focus (if specified): $ARGUMENTS
