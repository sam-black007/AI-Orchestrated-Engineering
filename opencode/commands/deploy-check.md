---
description: Run frontend/web build, lint, tests, and live browser verification before deployment.
agent: Master Orchestrator
subtask: false
---
Verify web application deployment readiness:
1. Run typecheck, lint, unit tests, and production build via `Frontend Developer` / `Tester` / `Web Deployer`.
2. Verify live/preview rendering and console errors using `browse` MCP.
Focus: $ARGUMENTS
