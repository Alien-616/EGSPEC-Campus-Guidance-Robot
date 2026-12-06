# Preliminary Engineering Specification and BOM Review

**Source document:** campus_guidance_robot_detailed_BOM_engineering_specifications.pdf  
**Source revision/date:** Engineering Design Pack Rev 0.1, 23 October 2026  
**Status:** Preliminary design and procurement planning only. Not a production drawing, supplier quotation or safety certification.

## Design basis recorded in the source
- Overall height: 1,500 mm.
- Upper-body width target: 400 mm; source explicitly distinguishes this from base/wheel-track width.
- Target mass: under 30 kg (aggressive and to be verified by weighing components).
- Drive layout: two independently driven wheels plus two support casters (differential drive).
- Operating surface: paved outdoor paths, modest ramps and joints; stairs/off-road terrain excluded.
- Runtime target: four hours, to be measured on the actual route.
- Autonomous navigation with manual mode for testing.
- Automatic docking is proposed.
- Raspberry Pi handles robot software; laptop-hosted Ollama is optional. Drive safety must work without Wi-Fi/LLM.

## Mechanical/drivetrain starting point
- Base footprint: approximately 500 × 600 mm, to be reassessed for tip stability and turning radius.
- Frame: welded mild-steel square tube with lightweight panels; select section/thickness after structural checks.
- Drive wheels: 12 in / 305 mm rubber tread.
- Support wheels: two outdoor-suitable casters; suspension preferred.
- Motors: 2 × 24 V brushed DC gearmotors, 150–200 W each, target 40–60 RPM output, encoders and fail-safe brake.
- Gearbox output torque target: at least 20 N·m rated per motor.
- Motor/gearbox mass target: no more than 3 kg each, supplier-confirmed.
- Request rated torque at intended RPM, torque-speed curve, continuous/stall current, encoder specification, brake details, dimensions, mass and duty-cycle limits before purchase.

## Battery and power starting point
- 25.6 V nominal LiFePO4 (8S), 42–45 Ah; nominal energy 1,075–1,152 Wh.
- Full-charge voltage typically 29.2 V; verify the exact pack's charging specification.
- BMS continuous discharge target at least 60 A; documented surge target 100 A or more for a defined interval, matched to actual drivetrain.
- Charger target: 29.2 V, 10 A CC/CV LiFePO4-compatible, approved for the selected pack.
- Monitor voltage, current, state of charge and temperature.
- The source estimates ~774 Wh available using illustrative 80% usable energy and 90% conversion efficiency. Four-hour average load limit is ~194 W; it suggests targeting measured 150–170 W. This is a calculation, not a runtime guarantee.
- Pi supply starting point: regulated 5.1 V, 5 A-capable DC-DC; auxiliary rail: regulated 12 V sized to accessories.
- Main fuse, branch protection, cable gauges, contactor and E-stop ratings must be calculated from final motor stall current, cable runs and component datasheets.

## Preliminary BOM categories and indicative budget
The source gives indicative INR ranges, not supplier quotations:
- Chassis/body: ₹8,000–15,000.
- Two 24 V brushed DC geared motors: ₹16,000–30,000.
- Two 12-inch wheels/hubs: ₹3,000–6,000.
- Two support casters: ₹2,000–4,000.
- Dual-channel brushed DC driver (example Cytron MDDS30 only if compatible): ₹6,200–9,500.
- ESP32/controller: ₹500–1,500.
- 25.6 V 42–45 Ah LiFePO4 pack with ≥60 A continuous BMS: ₹25,000–34,000.
- Compatible 29.2 V, 10 A charger: ₹4,500–5,500.
- DC-rated fuse/disconnect/contactor/E-stop hardware: ₹2,500–5,000.
- Wiring/connectors/loom: ₹1,500–3,000.
- DC-DC converters: ₹1,500–3,500.
- Outdoor-capable 360° 2D LiDAR candidate RPLIDAR S2: ₹35,000–47,000.
- IMU: ₹1,500–4,000.
- Near-field obstacle sensors: ₹2,000–5,000.
- Bumper switches: ₹800–2,000.
- Touchscreen/camera/microphone/speaker: ₹8,000–18,000.
- Storage/mounting/weather seals/miscellaneous: ₹3,000–7,000.
- Dock: ₹6,000–15,000.
- Source budget summary: estimated BOM ₹1.27–2.15 lakh; with 10% contingency, approximately ₹1.4–2.4 lakh. Excludes existing Raspberry Pi 4 (8 GB) and laptop/Ollama service.

## Software architecture in source
- Raspberry Pi: robot application, mapping/localization, navigation and touchscreen.
- ESP32 or equivalent: deterministic low-level motion and sensor handling.
- Laptop-hosted Ollama: optional conversational response service over Wi-Fi; must not control steering or safety.
- ROS 2 + Nav2 or equivalent: route planning, path following and obstacle-aware navigation.
- SLAM/localization suitable for selected LiDAR and campus environment.
- Encoder odometry + IMU: movement and heading estimation.
- ESP32 firmware: motor speed control, encoder processing, fault reporting, drive-disable response and watchdog.
- College knowledge base: verified buildings, departments, office hours, accessible routes and FAQs.
- Speech interface in the source: English, Tamil, Hindi and Malayalam (validate requirements).
- Battery/dock manager: thresholds, return-to-dock state machine, contact verification and charge/drive interlock.
- Optional RTK GNSS for long outdoor routes with correction data; basic GPS is not suitable as sole safe navigation.

## Automatic dock concept
Approach → align → stop → verify contact → enable charge → monitor → disable charge → undock. Dock needs mechanical guides, recessed self-aligning contacts, position/contact verification, motion interlock, approved charger and weather protection.

## Mandatory engineering gates
1. Clarify whether 400 mm is only upper-body width or strict total width including wheels.
2. Confirm motor datasheets and stall current before choosing driver, fuses and wiring.
3. Confirm battery discharge capability, BMS, charger profile, enclosure and mass.
4. Perform complete CAD mass-properties, wheel-load, center-of-gravity and tip-stability analysis.
5. Validate braking, emergency stop, obstacle blind zones, ramp traction, battery endurance, dock repeatability, navigation, speech and privacy before public trials.

## Important conflict with earlier concept material
An earlier presentation/blueprint depicts a four-hub-motor/two-hoverboard concept, while this Rev 0.1 engineering pack specifies two brushed DC drive wheels plus two casters. These are different drivetrain architectures and must not be combined. This repository uses the Rev 0.1 BOM as the current preliminary engineering baseline pending a formal design decision. The older presentation is retained as a concept reference only.

## Source limitation
All values are preliminary. Confirm exact part numbers, current ratings, supplier availability, taxes, environmental ratings and interfaces. This document is not a substitute for a qualified mechanical/electrical safety review.
