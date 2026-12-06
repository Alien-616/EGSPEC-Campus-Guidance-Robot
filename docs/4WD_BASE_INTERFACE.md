# 4WD Base Interface Contract

**Status:** Interface requirements only; no hardware protocol or motion firmware is implemented.  
**Applies to:** Four driven hub-motor wheel modules selected as the project mobile-base architecture.

## 1. Purpose

Define the boundary between ROS 2 navigation and the four-wheel motion-control subsystem without assuming an unverified motor model, controller, pinout or steering method.

## 2. Responsibility boundary

- Nav2 issues body-velocity intent through the ROS 2 base interface.
- The base interface validates limits and translates body motion into wheel setpoints only after the steering model and geometry are approved.
- The motion MCU/drive controllers enforce per-wheel limits, command freshness, watchdog behavior and hardware fault handling.
- Wheel feedback is returned as timestamped telemetry for odometry and diagnostics.
- The physical E-stop independently inhibits all four drives. Software must report E-stop state but cannot override it.

The AI concierge is not part of the motion-command path.

## 3. Required command semantics

The eventual ROS 2 interface should carry:
- Timestamp and command-frame identifier.
- Requested linear and angular velocity in documented SI units.
- Command validity/timeout policy.
- Explicit enable/disable state governed by the safety state machine.

Reject stale, malformed, non-finite and out-of-range commands. A missing command must result in a safe stop after a bounded timeout. Exact limits and timeout values are TBD pending risk assessment and hardware tests.

## 4. Required wheel telemetry

For each of the four wheel modules, publish where supported:
- Wheel/module identity and timestamp.
- Measured speed and direction.
- Encoder/Hall count or measured angular velocity.
- Drive-controller status and fault code.
- Temperature and current if the controller exposes reliable measurements.

Also publish:
- E-stop state and drive-enable state.
- MCU heartbeat/watchdog state.
- Battery voltage/current/state-of-charge only when measured by suitable hardware.
- Communication freshness and fault summary.

Do not synthesize or report unavailable telemetry as measured values.

## 5. Steering-model gate

The selected architecture is four driven wheels, but the steering model is not yet confirmed.

Before implementing wheel mixing, establish:
- Whether each wheel can be independently commanded in both directions.
- Whether the mechanical arrangement supports skid/differential steering.
- Wheel center coordinates, track width, wheelbase and effective rolling radius.
- Whether donor hoverboard controllers expose a supported command interface.
- Whether tire scrub loads and current during turns are acceptable.

Do not assume mecanum, Ackermann or skid steering. The chosen kinematics must match the actual wheel modules and chassis.

## 6. Safety state machine

Minimum conceptual states:
- **DISABLED:** drive outputs inhibited.
- **READY:** hardware checks pass; no motion command active.
- **ACTIVE:** valid fresh commands are being executed within approved limits.
- **STOPPING:** controlled stop requested or command timeout detected.
- **FAULT:** fault latched; motion inhibited.
- **E_STOP:** physical E-stop active; all drive enables inhibited.

Reset from FAULT/E_STOP must require the physical condition to be cleared and a deliberate operator reset. Reconnection or a new AI request must never automatically restart motion.

## 7. Bring-up sequence

1. Inspect and identify all four wheel modules and controller datasheets.
2. Approve electrical schematic, grounding, protection, connectors and E-stop circuit.
3. Verify controller communication with motor power disconnected.
4. Verify E-stop and watchdog logic with drive enable inhibited.
5. Test each wheel independently, raised off the ground and current-limited.
6. Verify direction, feedback polarity, command timeout and fault reporting.
7. Validate four-wheel mixing at very low speed in a controlled exclusion area.
8. Measure stopping distance, turning current, controller/motor temperature and traction on representative surfaces.
9. Integrate odometry and ROS 2/Nav2 only after the base behavior is repeatable.

## 8. Parameters intentionally left unset

Motor model, controller protocol, bus voltage, wheel radius, wheel geometry, steering mode, speed/current limits, command timeout, feedback resolution, ROS 2 distribution and MCU pin map are all TBD. Populate these from approved datasheets and measurements, not guesses.
