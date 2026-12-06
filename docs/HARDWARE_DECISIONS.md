# Hardware Decisions and Open Gates

## Decision record — drivetrain architecture

**Decision:** Adopt a four-wheel-drive (4WD) mobile base with four driven hub-motor wheel modules.  
**Decision authority:** Project owner confirmation in the project conversation, 2026-12-06.  
**Status:** Architecture selected; component-level design is open.

This supersedes the Rev 0.1 proposal of two 24 V brushed DC drive wheels plus two support casters. The old 2WD BOM and motor calculations must not be reused as 4WD specifications.

## 4WD implementation options still open

- Four individual hub motors with a dedicated controller per wheel.
- Four hub motors controlled by paired or integrated multi-channel controllers.
- Two dual-wheel donor assemblies (the older concept refers to two hoverboard donor units), if inspection confirms they can be safely integrated.

No option is approved until exact hardware is identified and its electrical, mechanical and control interfaces are verified.

## Steering and control decision gate

Confirm whether the selected wheel modules support independent bidirectional speed control. If so, evaluate skid/differential steering with a four-wheel speed mixer. Calculate tire scrub loads, turning current and controller thermal load. If the donor hardware uses a different steering/control model, document that model and implement a matching ROS 2 base interface. Do not assume mecanum, Ackermann or skid steering without the actual wheel and chassis design.

## Current project targets (not validated ratings)

- Approx. 600 × 600 mm base footprint.
- Approx. 1500 mm overall height.
- 60 kg payload target, excluding robot mass.
- Four-hour runtime target.
- Campus paths and ramps.
- Earlier ₹75,000–₹1,00,000 budget target; re-estimate for four hub motors, controllers and protection.
- 24 V was previously discussed but is not a confirmed hub-motor bus voltage.

## Required evidence before procurement

For each motor/wheel module obtain:
- Exact make/model and manufacturer datasheet.
- Rated bus voltage, phase voltage/current and battery current limits.
- Continuous and peak power/current, duty cycle and thermal limits.
- Torque-speed curve or validated wheel-force data.
- Hall/encoder feedback type, resolution, voltage levels and wiring.
- Controller command interface, direction support and communication protocol.
- Brake details and fail-safe behavior; assume no mechanical brake until proven.
- Wheel diameter/width, mounting geometry, mass and environmental rating.

For the rest of the system:
- Chassis CAD, load cases, wheel loads, CG and tip-stability analysis.
- Controller topology and compatibility with four motors.
- Battery chemistry/configuration, BMS, charger and protection.
- Main disconnect, contactor, branch fuses, cable sizes and connectors.
- Independent E-stop circuit that inhibits all four drives.
- MCU watchdog, command timeout and restart interlock.
- Raspberry Pi/ROS 2 and sensor interface compatibility.

## Decisions required before motor firmware
1. Record exact motor and controller part numbers.
2. Select and document steering mode and wheel-speed mixing.
3. Verify all electrical ratings and feedback signal levels.
4. Approve schematic, connector pinout, wiring and protection.
5. Implement E-stop and watchdog independently of the AI application.
6. Bench-test each drive with wheels raised and current-limited.
7. Verify stop behavior and braking before floor testing.

## Safety rule
Do not enable motor outputs based only on this document. Motion firmware requires approved datasheets, electrical schematic, verified pin map, E-stop design and staged test plan. The AI host must never directly command PWM or bypass the navigation stack.

## Decision record template
| Field | Value |
|---|---|
| Decision ID | HW-XXX |
| Item | |
| Options considered | |
| Selected option | |
| Evidence / datasheet | |
| Owner and date | |
| Approval / revision | |
