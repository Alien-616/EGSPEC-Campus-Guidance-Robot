# Project State

**Institution:** E.G.S. Pillay Engineering College, Nagapattinam, Tamil Nadu  
**State:** Requirements and preliminary architecture documented; implementation has not yet been independently audited.

## Product objective
Build a real-time autonomous campus receptionist and guide robot. It must answer visitors using verified institutional information and physically escort visitors to registered campus destinations.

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
- **Perception:** USB camera, signboard recognition/OCR and semantic building confirmation. Camera recognition is not the sole continuous localization source.
- **Embedded control:** MCU, motor driver, feedback and command watchdog.
- **Safety:** independent physical emergency stop and deterministic stop behavior on faults.

## Preliminary hardware/software context
A Raspberry Pi and ESP32-based split controller have been discussed. A Windows laptop may host Ollama/local AI and optional cloud-model adapters. These are architecture inputs to audit, not proof of a working integration. Exact hardware models, operating systems, ROS 2 distribution, motor/driver ratings, sensors and power components must be recorded from the actual build.

## MVP acceptance sequence
- Survey and bound a small campus pilot area.
- Verify manual drive, emergency stop and MCU watchdog.
- Bring up ROS 2 base interface and odometry.
- Map the area and verify localization.
- Demonstrate Nav2 point-to-point goals and pedestrian-safe obstacle handling.
- Register three destinations with waypoints.
- Recognize registered building signboards and use confidence thresholds.
- Answer a small set of FAQs from approved, source-tracked college documents.
- Demonstrate greet → answer → confirm destination → navigate → verify arrival.

## Open decisions / audit items
- Existing hardware inventory and actual wiring.
- Motor, gearbox, wheel, encoder and driver part numbers and electrical ratings.
- Battery chemistry/capacity, BMS, fuses, charging and emergency-stop circuit.
- LiDAR model, camera model and sensor placement.
- ROS 2 distribution and target compute platform.
- Campus map, waypoint registry, restricted areas and safe operating envelope.
- Speech recognition and text-to-speech stack, language validation and privacy policy.
- College knowledge sources, retrieval update process and source-validity policy.
- Verified test evidence for all claimed capabilities.

## Evidence status
No navigation success rate, recognition accuracy, answer accuracy, runtime, payload capability or safety validation is claimed by this repository baseline. Record each test in the engineering log before changing status to Tested or Validated.
