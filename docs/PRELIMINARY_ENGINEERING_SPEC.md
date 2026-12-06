# Preliminary Engineering Specification — 4WD Baseline

**Institution:** E.G.S. Pillay Engineering College (EGSPEC), Nagapattinam  
**Revision:** 0.2 — 4WD architecture baseline  
**Status:** Architecture selected by project owner; detailed component design and safety validation remain open.  
**Supersedes:** The Rev 0.1 two-driven-wheel plus two-caster drivetrain as the repository's active baseline.

## 1. Design decision

The project owner has selected a **four-wheel-drive (4WD) mobile platform** as the final architecture direction. The active concept is a four-wheel base using four driven hub-motor wheel modules. This replaces the earlier 2WD differential-drive proposal in Rev 0.1.

This is an architecture decision, not confirmation that the motors, controllers, battery, wiring or chassis have been purchased or validated.

### 1.1 What is and is not fixed

| Item | Current baseline | Status |
|---|---|---|
| Drive layout | Four driven wheels (4WD) | Selected |
| Drive units | Four hub-motor wheel modules | Concept baseline; exact model unknown |
| Steering | Coordinated electronic wheel-speed control is the working concept | Must confirm motor type, direction control and turning geometry |
| Chassis footprint | Approx. 600 × 600 mm | Preliminary project target; CAD verification required |
| Payload | 60 kg target, excluding robot mass | Preliminary target; structural/stability verification required |
| Overall height | Approx. 1500 mm | Preliminary target |
| Operating environment | Campus paths and ramps; indoor/outdoor pilot | Requires surveyed operating envelope |
| Runtime | Four-hour target | Not measured |
| Supply architecture | 24 V was previously discussed | **Not approved for hub motors**; verify motor/battery compatibility |
| Budget | ₹75,000–₹1,00,000 preliminary target | Not a supplier quotation; likely needs re-estimation |

Do not carry over the Rev 0.1 two-motor torque, 40–60 RPM, 12-inch wheel, 25.6 V 42–45 Ah battery or two-caster assumptions into the 4WD design without recalculation. Those figures belonged to the superseded 2WD concept.

## 2. 4WD drivetrain concept

The platform is intended to use four independently driven hub-motor wheels. The final steering method must be selected from the actual motor and wheel-module capabilities:

- **Skid/differential steering:** vary left-side and right-side wheel speeds, requiring suitable wheel traction and a chassis designed for scrub loads.
- **Other steering arrangement:** use only if the selected wheel modules and mechanical design support it.

The phrase “four hub motors / two hoverboard donor units” appears in older concept material. Whether the donor units are retained, mechanically separated or replaced by individual motors is not yet verified. The design must not assume a specific hoverboard controller or motor pinout.

Before procurement, obtain for each motor/module:
- Manufacturer and exact model; rated voltage and phase/current specifications
- Continuous and peak power/current, temperature limits and duty rating
- Torque-speed curve or validated wheel-force data
- Hall/encoder feedback type, resolution and signal voltage
- Direction/speed command interface and controller compatibility
- Brake capability, if any; do not assume a hub motor has a fail-safe brake
- Wheel diameter, width, mass, mounting pattern and environmental rating

## 3. Mechanical design targets

- Nominal base footprint target: 600 × 600 mm, including wheels only if confirmed by the CAD envelope.
- Payload target: 60 kg, excluding robot mass; treat as a requirement to validate, not a rated capacity.
- Overall height target: approximately 1500 mm.
- Four-wheel load distribution must be calculated for level ground, ramps, braking, turning and uneven surfaces.
- Determine frame material/section, wheel mounts, bearing interfaces, fasteners, guards, enclosure and service access from the load cases.
- Perform CAD mass-properties and center-of-gravity analysis. Check static tip margin and dynamic stability with the maximum payload and raised structures.
- Define ground clearance, ramp grade, step/joint limits, turning envelope and obstacle-clearance limits from the surveyed campus route.

No frame thickness, motor torque, wheel size or structural safety factor is approved by this preliminary document.

## 4. Electrical and power architecture

The earlier 24 V battery concept is retained only as a design question. Hub motors and their controllers must be selected first, then the battery voltage and power distribution must be engineered around their actual requirements.

Required design work:
1. Establish motor/controller bus voltage and maximum simultaneous current.
2. Calculate continuous and peak current for four-wheel acceleration, turning, ramp climbing and stall/fault cases.
3. Select battery chemistry, series/parallel configuration, capacity, BMS and charger from measured duty cycle and manufacturer limits.
4. Size the main disconnect, DC-rated contactor, branch fuses, conductors and connectors for fault current and installation conditions.
5. Design isolated/reglated compute and sensor rails for Raspberry Pi, ESP32, LiDAR, camera, display and audio equipment.
6. Add voltage/current/temperature monitoring and a safe low-battery state.
7. Design an independent physical E-stop path that inhibits all wheel-drive controllers, with deliberate reset and restart interlock.

Do not publish fuse values, wire gauges, pinouts or a final wiring diagram until exact component datasheets and cable runs are available.

## 5. Control and navigation architecture

- Four wheel controllers/drives receive bounded commands from a low-level motion controller.
- The ESP32 or a suitably capable motor-control MCU is responsible for deterministic command handling, wheel feedback where supported, fault reporting and command timeout.
- Raspberry Pi hosts the robot application and ROS 2 navigation stack, subject to OS/distribution compatibility.
- ROS 2 base interface must expose measured wheel state and odometry with documented coordinate frames and units.
- Nav2 owns route planning, obstacle-aware navigation and goal execution.
- LiDAR, IMU, wheel feedback and camera perception are fused/used according to a validated localization design.
- The concierge/LLM can request only a registered destination. It cannot send PWM, bypass Nav2 or clear a safety fault.

The exact ROS 2 hardware interface and motor-control protocol remain unimplemented.

## 6. Safety requirements and engineering gates

Before any powered wheel test:
- Approve a complete electrical schematic and connector/pin map.
- Confirm motor controller compatibility with all four motors and the chosen steering mode.
- Demonstrate that physical E-stop removes drive enable independently of the Pi, ESP32 application task, Wi-Fi and AI host.
- Demonstrate watchdog/communication timeout behavior and safe restart interlock.
- Verify wheel direction and speed command limits with wheels raised and drive power current-limited.
- Verify braking/coast behavior and stopping distance on a controlled test surface.
- Validate over-current, over-temperature, undervoltage and sensor/communication fault responses.
- Conduct staged tests with an exclusion zone, spotter and no public passengers.

A software stop command is not a substitute for the independent E-stop circuit. No public operation is permitted based on this specification alone.

## 7. Required verification calculations

- Total mass, payload and wheel normal loads for nominal and worst-case CG.
- Motor torque/wheel force and gradeability at target speed.
- Peak and continuous current for all four drives.
- Braking torque and stopping distance on the worst permitted surface/grade.
- Static and dynamic tip-over margin during turning, braking and ramp transitions.
- Battery energy budget and measured four-hour mission duty cycle.
- Thermal performance of motors, controllers, battery and wiring.
- Structural strength, fatigue and mounting integrity.
- Turning radius/scrub loads and obstacle clearance.

## 8. Preliminary BOM categories

The 4WD BOM must be rebuilt from selected parts. At minimum it must include:
- Four matched hub-motor wheel modules and compatible drive controllers
- Mechanical chassis, four motor mounts, guards and enclosure
- Battery pack, BMS, charger, main disconnect, contactor and branch protection
- Independent E-stop hardware and safety wiring
- Raspberry Pi and regulated supply
- ESP32 or selected motor-control MCU and interface/isolator hardware
- LiDAR, IMU, camera and any required wheel feedback sensors
- Touchscreen, microphone, speaker and status indicators
- Cables, connectors, glands, mounting hardware and service spares
- Optional docking hardware, only after charge interlock and alignment design

The previous ₹1.27–2.15 lakh 2WD BOM estimate is not a valid 4WD estimate. Requote all major items and recalculate contingency after the four-drive architecture is specified.

## 9. Open decisions

- Exact hub motor model and whether four individual modules or two donor hoverboard assemblies will be used.
- Controller architecture: one controller per wheel, paired controllers or integrated four-channel controller.
- Steering method and wheel-speed mixing.
- Motor bus voltage and battery configuration.
- Wheel diameter/width, tire compound and mounting.
- Brake strategy and independent E-stop implementation.
- Final chassis footprint, material, mass and payload rating.
- Compute board, ROS 2 distribution and sensor interfaces.
- Campus operating envelope, speed limit, ramp grade and runtime test route.
- Revised supplier-backed BOM and project budget.

## 10. Revision history

- **Rev 0.1:** preliminary 2WD differential drive with two 24 V brushed DC gearmotors and two casters; superseded as active drivetrain baseline.
- **Rev 0.2:** project owner selected 4WD architecture with four driven hub-motor wheel modules. Component selection, calculations, detailed CAD, electrical design and validation remain open.
