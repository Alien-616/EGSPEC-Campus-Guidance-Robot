# Safety and Risk Controls

This robot is intended to operate around campus visitors. Public operation requires documented engineering review and controlled testing.

## Mandatory controls
- Physical emergency stop wired to interrupt motor-drive power independently of application software.
- Embedded watchdog that stops drive outputs on communication timeout.
- Safe default state after boot, reset, brownout or firmware fault.
- Motor-driver and battery protection sized from actual motor stall current and wiring ratings.
- Guards for wheels, gears, pinch points and exposed electrical terminals.
- Battery enclosure, fuse protection, BMS and suitable charging procedure.
- Speed limits and supervised testing before operation near people.
- Manual recovery method and clear fault indication.

## Before powered motion tests
1. Verify wiring against the reviewed schematic.
2. Confirm polarity, grounding, voltage compatibility and fuse ratings.
3. Test emergency stop with motor power isolated from control electronics.
4. Test watchdog and invalid-command rejection.
5. Raise wheels off the ground for initial motor-direction tests.
6. Use current-limited power and measure current/temperature.
7. Record test setup, firmware revision, results and observed faults.

## Mechanical risks
The tall chassis and payload target require centre-of-gravity, tipping, braking, wheel-load and ramp analysis. Do not infer safe payload or ramp capability from motor RPM or chassis dimensions alone.

## Release restriction
Do not deploy around visitors until emergency stop, braking, obstacle response, stability, battery protection and operational procedures have been verified.
