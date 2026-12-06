# Hardware Decisions and Open Gates

## Purpose
Keep preliminary concepts separate from approved, purchased and verified hardware.

## Known design conflict
Two incompatible drivetrain concepts appear in the project material:

1. The Rev 0.1 preliminary engineering baseline describes two independently driven 24 V brushed DC wheels plus two support casters.
2. Older concept/presentation material describes a four-hub-motor / two-hoverboard arrangement.

These are alternative architectures. Do not combine their motor counts, controllers, wiring or firmware. The two-drive-wheel plus two-caster arrangement is the provisional documentation baseline only; it is not a final approved design.

## Preliminary items requiring verification
The Rev 0.1 engineering material proposes:
- Approximately 1500 mm overall height
- Approximately 305 mm (12 inch) drive wheels
- Two 24 V, 150–200 W geared motors, target 40–60 RPM
- Encoder feedback and fail-safe braking
- 25.6 V LiFePO4 battery, proposed 42–45 Ah
- 2D LiDAR, IMU, wheel encoders and USB camera
- Raspberry Pi for high-level application/navigation and ESP32 for low-level control

These are preliminary targets, not procurement-approved specifications. Confirm load, total mass, center of gravity, terrain, gradient, speed, duty cycle, required runtime and stopping distance before selecting components.

## Decisions required before motor firmware
- Select the drivetrain architecture and document the approved revision.
- Confirm motor datasheets: rated voltage, continuous/peak current, gearbox ratio, output torque, speed and encoder interface.
- Select a motor driver from measured stall/peak current with thermal and over-current protection.
- Specify brake type, fail-safe state and independent E-stop circuit.
- Confirm battery chemistry, series configuration, BMS continuous/peak current, charger, fuse and disconnect.
- Confirm wheel diameter, caster arrangement, footprint, payload and stability margins.
- Approve controller pin map, connector types, wire gauges, grounding and electrical protection.
- Confirm sensor models, interfaces, mounting positions and field of view.
- Confirm Raspberry Pi model, operating system and ROS 2 distribution compatibility.

## Safety rule
Do not enable motor outputs based only on this document. Motion firmware requires an approved electrical schematic, verified pin map, motor-driver datasheet, E-stop design and staged test plan.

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
