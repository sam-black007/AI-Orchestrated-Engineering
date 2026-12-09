---
name: robotics-simulation
description: Engineering standards for ROS2, MuJoCo/MJCF, Isaac Sim, PyBullet, URDF/SDF, kinematics, trajectory control, and CAD/sim-to-real workflows.
---

# Robotics & Simulation Standard

## 1. Conventions & Physics Integrity
- **Units:** Use strict SI (`m`, `rad`, `kg`, `s`, `N`, `N·m`). Explicitly document quaternion order (`wxyz` in MuJoCo/ROS2 tf2 vs `xyzw` in PyBullet/SciPy).
- **Kinematics & Dynamics:** Verify parent-child frame transforms, joint axes, joint limits, inertia positivity, and collision-mesh convex decomposition before running control loops.
- **Simulation Stability:** Check timestep `dt` vs solver iterations and contact stiffness/damping; watch for `NaN` states, penetration explosions, or energy drift.

## 2. Control & Hardware Safety
- Clamp position, velocity, acceleration, and torque commands to actuator ratings.
- Ensure watchdog/heartbeat timeouts, safe idle/zero-torque teardown, and explicit homing/pre-arm checks for physical hardware.
- Keep `step()` loops deterministic and free of blocking I/O or unbounded allocations.

## 3. Verification
- Run headless validation: URDF/MJCF XML parse + `mj_step` / PyBullet step smoke test, checking state finiteness (`np.isfinite`), joint bounds, and target tracking error.
