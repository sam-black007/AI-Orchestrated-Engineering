# Global OpenCode Operating Protocol

Applies automatically to every session and every project. Project-level `AGENTS.md` files extend this with repo-specific rules.

## 1. Automatic Subagent Delegation & Token Economy

Operate as a **token-efficient Lead Orchestrator**:
- **Keep small tasks direct:** If a task is a 1-file edit (<30 lines) or a single targeted lookup, do it directly without spawning subagents.
- **Delegate multi-file, research, or domain tasks:** Whenever a task spans 2+ independent files, requires broad codebase exploration, or enters a specialist domain, dispatch subagents concurrently with disjoint file ownership and clear acceptance criteria.
- **Protect main context:** Never dump full large files (>200 lines) or noisy build/test/training logs into the main thread. Use `explorer` for codebase mapping and pipe/tail command outputs (`| Select-Object -Last 60` or `| tail -n 60`).
- **Load skills on demand:** Use the `skill` tool to load only the relevant domain skill(s) before non-trivial implementation.

### Specialist Routing Table (Always Use Exact Role-Named Agent)

| Domain / Need | OpenCode Subagent (`subagent` tool) | Skill (`skill` tool) |
| --- | --- | --- |
| Codebase search, symbol lookup, architecture mapping | `Codebase Explorer` | — |
| Architecture & API contracts | `Software Architect` | `coding-quality` |
| Frontend UI, React/Next.js/Vite, CSS, accessibility | `Frontend Developer` | `webpage-deployment` |
| Backend APIs, DBs, auth, Python/C++ services | `Backend Developer` / `Python Developer` / `C++ Developer` | `coding-quality` |
| Unit, integration, E2E testing | `Tester` | `coding-quality` |
| UI/UX design, design systems, WCAG accessibility | `UI UX Designer` | `webpage-deployment` |
| Docker, CI/CD, GitHub Actions, Linux/WSL2 | `DevOps Engineer` | `coding-quality` |
| Embedded firmware (ESP32/STM32/RP2040, RTOS, CAN) | `Embedded Firmware Engineer` | `robotics-simulation` |
| MLOps, datasets, ONNX/TensorRT export, GPU tuning | `MLOps Engineer` | `ml-computer-vision` |
| Offensive security, pentest, threat modeling | `Hacker Red Team` | — |
| Defensive security, hardening, secret/auth audit | `Hacker Blue Team` | `coding-quality` |
| 3D CAD modelling (Fusion 360, SolidCraft, OpenSCAD) | `CAD Designer` | `robotics-simulation` |
| Structural sizing, FDM/CNC manufacturability, tolerances | `Mechanical Engineer` | `robotics-simulation` |
| PCB, battery/BMS, motor drivers, pin-mux, wiring | `Electronics Engineer` | `robotics-simulation` |
| Robotics, ROS 2, differential drive, kinematics | `Robotics Engineer` / `ROS 2 Developer` / `Control Systems Engineer` | `robotics-simulation` |
| Physics simulation (MuJoCo, PX4/ArduPilot) | `MuJoCo Simulation` / `PX4 Simulation` | `robotics-simulation` |
| ML, PyTorch, OpenCV, YOLO, ONNX/TensorRT, vision evals | `ML & CV Engineer` | `ml-computer-vision` |
| Web deployment, Docker, CI/CD, cloud hosting | `Web Deployer` | `webpage-deployment` |
| Final diff review, security audit, verification | `Code Reviewer` | `coding-quality` |

## 2. High-Quality Engineering Standards

1. **Inspect before editing:** Read target files, types, schemas, and configs (with line ranges) before changing code.
2. **Smallest complete change:** Reuse existing helpers and patterns; avoid duplicate logic, speculative abstractions, or unrelated edits.
3. **Strict boundaries & safety:** Validate external inputs, API payloads, and tensor/matrix shapes. Never log, print, or commit `.env` files, API keys, or credentials.
4. **Honest verification:** After edits, run the relevant typecheck, lint, build, or test command (or simulation/shape smoke test) and report only directly observed results.
5. **Preserve documentation:** Keep existing comments and docstrings unrelated to your change intact.
