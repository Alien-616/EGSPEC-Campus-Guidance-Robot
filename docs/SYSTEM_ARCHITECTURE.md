# System Architecture

## 1. Product architecture
The robot is a campus receptionist and physical guide. Its visitor workflow combines source-grounded dialogue with a separately governed navigation system.

```text
Visitor (microphone / touchscreen)
        |
        v
Concierge application
  - Dialogue manager
  - College knowledge retrieval (approved, source-tracked facts)
  - Speech-to-text / text-to-speech
  - Destination intent -> registered destination ID
        |
        v
Navigation interface (ROS 2 actions / status)
        |
        v
ROS 2 navigation stack
  - Nav2 path planning and execution
  - SLAM Toolbox for mapping
  - AMCL or suitable map localization where appropriate
  - LiDAR, IMU and wheel odometry
  - Obstacle detection / recovery
  - Camera signboard recognition as semantic confirmation
        |
        v
ROS 2 4WD base interface
        |
        v
Motion MCU / drive controllers -> four hub-motor wheels

Physical emergency stop -> independent inhibit for all four wheel drives
```

## 2. Compute placement (preliminary)
A Raspberry Pi is proposed for robot-side applications, voice I/O, camera and interface coordination. An ESP32 or suitable motor-control MCU is proposed for deterministic low-level control. A Windows laptop may host Ollama and optional cloud-model adapters during development. Exact deployment split must be confirmed against audited hardware and network design.

## 3. 4WD base architecture
The selected mobile-base direction is four driven hub-motor wheel modules. Exact motor models and controller topology are not yet selected.

The base interface must:
- Accept bounded body-velocity commands from the ROS 2 navigation stack, not natural-language or arbitrary PWM commands.
- Convert body motion to four wheel setpoints using the selected steering model.
- Read available Hall/encoder feedback and publish wheel state/odometry.
- Enforce command limits, freshness checks, watchdog timeout and fault states.
- Report drive enable, E-stop state, controller faults and battery telemetry where instrumented.

Skid/differential steering is a candidate only if the chosen wheel modules support independent bidirectional speed control and the chassis is designed for tire scrub loads. Do not assume steering mode until hardware inspection and datasheets confirm it.

## 4. Separation of responsibilities
- Concierge interprets questions and proposes a registered destination.
- College knowledge service answers from approved institutional sources and preserves provenance, retrieval date and validity.
- Navigation stack owns localization, planning, obstacle avoidance, recovery, movement execution and goal result reporting.
- Base interface and MCU enforce motion limits, command timeout and safe stopping.
- LLM/cloud service must never directly command wheel PWM, override E-stop or bypass Nav2.

## 5. Destination and building registry
Each destination should include stable ID, canonical name, visitor-friendly aliases, map frame and waypoint/pose, building sign text and optional visual references, approved description and source references, plus accessibility/restriction notes. Camera/OCR recognition is a semantic cue for building identity or arrival confirmation, not the sole continuous localization mechanism. Low-confidence or conflicting observations must not cause the robot to guess.

## 6. Conceptual service interfaces
These are design examples, not implemented APIs:
- ask_question(text, language) -> answer, sources, confidence
- search_college_knowledge(query) -> sourced facts
- list_destinations() -> destination registry
- navigate_to(destination_id) -> navigation goal/result
- get_robot_status() -> pose, localization state, battery, safety state
- recognize_building(frame) -> building_id, confidence, evidence
- cancel_navigation()
- request_human_assistance(reason)

Use explicit versioned schemas, timeouts, authentication where appropriate and defined failure responses.

## 7. Safety contract
- Physical E-stop must inhibit all four motor drives independently of application computer, AI host, Wi-Fi and cloud.
- MCU/controller watchdog must stop or inhibit drive on command timeout, invalid state or fault.
- Reject malformed, stale, unknown and out-of-range commands.
- Apply conservative speed limits around people.
- Never push through pedestrians or obstacles.
- On localization loss, stop safely and use controlled recovery; request human assistance if unresolved.
- Never announce arrival unless navigation reports success and destination confirmation policy is satisfied.
- On cloud/network loss, preserve safe stopping and local fallback behavior where available.

## 8. Interfaces to finalize
Concierge ↔ college knowledge base; concierge ↔ destination registry; concierge ↔ ROS 2 navigation action interface; ROS 2 4WD base interface ↔ motion MCU/drive controllers; four wheel drives ↔ motor feedback; LiDAR, camera, odometry and IMU ↔ ROS 2. Record message schemas, frame IDs, update rates, voltage levels, pinouts, timeouts and fault behavior in interface specifications.
