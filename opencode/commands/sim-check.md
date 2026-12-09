---
description: Run robotics and physics simulation validation (MuJoCo/URDF/kinematics/safety checks).
agent: Master Orchestrator
subtask: false
---
Validate robotics and simulation assets in the current workspace:
1. Use `eng-orchestrator` (`orch_verify_project` with `run_sim_checks: true`) and `MuJoCo Simulation` / `Robotics Engineer` to check URDF/MJCF validity, SI units, inertia/joint bounds, and headless physics stepping.
Focus: $ARGUMENTS
