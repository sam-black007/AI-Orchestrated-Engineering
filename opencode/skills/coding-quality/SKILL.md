---
name: coding-quality
description: Production software engineering standards for architecture, clean diffs, error handling, security boundaries, and test verification.
---

# Coding Quality Standard

## 1. Before Writing Code
- Read the target file(s), callers, types/schemas, and tests first.
- Reuse existing project utilities, error types, and patterns; never reimplement what already exists.

## 2. Implementation Rules
- **Single-purpose & shallow nesting:** Split long functions into clear helpers and use early returns.
- **No duplication:** Parameterize shared logic instead of copy-pasting blocks.
- **Explicit error handling:** Never swallow exceptions silently; propagate contextual errors at boundaries.
- **Boundary validation:** Validate external inputs (HTTP payloads, CLI args, env vars, file I/O, AI tool outputs).
- **Minimal diff:** Do not refactor unrelated code or strip existing docstrings/comments.

## 3. Verification Gate
- Run the project's typecheck, linter, and relevant unit/integration tests after the final edit.
- Report only directly observed results (command run, pass/fail counts, any skipped/mocked scope).
