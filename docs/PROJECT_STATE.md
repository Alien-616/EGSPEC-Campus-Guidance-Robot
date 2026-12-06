# Project State

**Institution:** E.G.S. Pillay Engineering College, Nagapattinam, Tamil Nadu  
**State:** Requirements and preliminary architecture documented; implementation has not yet been independently audited.

## Product objective
Build an autonomous campus receptionist and guide robot. It must answer visitors using verified institutional information and physically escort visitors to registered campus destinations.

## Selected mobile-base direction
The project owner selected a **4WD architecture with four driven hub-motor wheel modules**. This supersedes the earlier 2WD plus two-caster concept as the active direction. It does not yet define exact motors, motor controllers, steering geometry, bus voltage, battery or brakes.

Current project targets carried forward from earlier project discussions:
- Approx. 600 × 600 mm base footprint.
- Approx. 1500 mm overall height.
- 60 kg payload target, excluding robot mass.
- Four-hour runtime target.
- Campus paths and ramps, subject to route survey.
- Earlier ₹75,000–₹1,00,000 budget target requires a new 4WD cost estimate.
- A 24 V supply was previously discussed but must not be assumed compatible with the selected hub motors.

## Visitor workflow
1. Greet the visitor and ask how to help.
2. Understand the question and preferred language.
3. Retrieve source-backed college information.
4. If escort is requested, confirm a registered destination.
5. Ask the navigation system to execute the destination goal.
6. Confirm arrival only when navigation reports success and destination evidence is sufficient.
7. Offer further help or human assistance.

## System responsibilities
- **Concierge service:** dialogue, college knowledge retrieval, answer provenance and destination intent.
- **ROS 2 navigation:** mapping, localization, route planning, obstacle avoidance, recovery and goal execution. Nav2 and SLAM Toolbox are the preliminary stack; AMCL may be used on a known map where appropriate.
- **Perception:** LiDAR, IMU, wheel feedback and USB camera; signboard recognition/OCR is semantic confirmation, not sole localization.
- **Embedded control:** MCU and compatible multi-wheel drive electronics, wheel feedback, command watchdog and fault reporting.
- **Safety:** independent physical E-stop that inhibits all four wheel drives and deterministic stop behavior on faults.

## MVP acceptance sequence
- Survey and bound a small campus pilot area.
- Audit all four wheel modules, controllers, wiring, battery and emergency stop.
- Verify manual drive, wheel direction, E-stop and MCU watchdog with wheels raised and a controlled power source.
- Bring up ROS 2 base interface and measured wheel odometry.
- Map the area and verify localization.
- Demonstrate Nav2 point-to-point goals and pedestrian-safe obstacle handling.
- Register three destinations with waypoints.
- Recognize registered building signboards and use confidence thresholds.
- Answer a small set of FAQs from approved, source-tracked college documents.
- Demonstrate greet → answer → confirm destination → navigate → verify arrival.

## Open decisions / audit items
- Exact hub motor and controller part numbers, topology, interfaces and current ratings.
- Steering method, wheel size, mounts and chassis load paths.
- Battery chemistry/voltage/capacity, BMS, fuses, charger and E-stop circuit.
- Actual payload mass distribution, CG and stability margin.
- LiDAR, camera and IMU model and placement.
- ROS 2 distribution, Pi OS and base interface.
- Campus map, waypoint registry, restricted areas and safe operating envelope.
- Speech recognition/TTS stack, language validation and privacy policy.
- College knowledge sources and update/provenance process.
- Verified test evidence for all claimed capabilities.

## Evidence status
No navigation success rate, recognition accuracy, answer accuracy, runtime, payload capability or safety validation is claimed by this repository baseline. Record each test in the engineering log before changing status to Tested or Validated.
