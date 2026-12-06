# Test Strategy

## Purpose
Define evidence required before the EGSPEC Campus Guidance Robot is described as functional or permitted to operate around visitors.

## Current status
The repository currently contains a small FastAPI scaffold and an ESP32 serial diagnostic scaffold. The tests under `ai-server/tests` cover only the API's safe scaffold responses. No robot hardware, navigation, perception, voice or end-to-end tests are currently implemented.

## Test levels

### 1. Software unit tests
- Validate API response schemas and error handling.
- Validate destination registry parsing and reject malformed or unapproved entries.
- Validate command authorization and timeout behavior when those modules are implemented.
- Run Python linting and unit tests in CI.

### 2. Interface and integration tests
- Verify Raspberry Pi ↔ ESP32 communication, message framing, checksum and timeout handling.
- Verify telemetry is marked stale when updates stop.
- Verify AI services can request only registered destinations and cannot issue motor PWM commands.
- Verify loss of Wi-Fi, LLM service or touchscreen does not disable local safety functions.

### 3. Hardware-in-the-loop tests
- Verify each of the four wheel modules independently: identity, direction, feedback polarity, speed response and fault reporting.
- Verify four-wheel command mixing only after the steering model and wheel geometry are approved.
- Verify physical E-stop removes drive enable from all four motor controllers independently of the Raspberry Pi, application MCU task and network.
- Verify MCU/controller watchdog and command timeout produce a safe stop on every wheel.
- Verify per-wheel controller current/temperature, feedback freshness, braking/coast behavior and restart interlock.
- Measure turning current/scrub load and stopping distance on the intended surfaces.
- Verify battery protection, fusing, wiring temperature and low-voltage shutdown.

### 4. Navigation and perception tests
- Validate LiDAR coverage and obstacle detection at the robot's full footprint.
- Validate odometry and localization on surveyed campus routes.
- Test stopping distance, turning clearance, narrow passages, ramps and localization recovery.
- Test signboard OCR under different lighting and viewing distances; OCR must not silently invent a destination.

### 5. Visitor and field acceptance
- Start with a controlled, access-restricted test area and a spotter.
- Progress from stationary tests to low-speed empty-floor tests, then supervised route trials.
- Record route, payload, speed, surface, environmental conditions, faults and measured stopping distance.
- Do not conduct public demonstrations until the safety and field acceptance gates are signed off.

## Evidence record
For every test record:
- Test ID, date, firmware/software commit and hardware revision
- Preconditions, equipment and procedure
- Expected result and measured result
- Pass/fail, logs, photos or video reference
- Defect ID and retest result

## Release gate
A feature is not “validated” until its test evidence is recorded. Passing software tests does not establish mechanical, electrical or public-operation safety.
