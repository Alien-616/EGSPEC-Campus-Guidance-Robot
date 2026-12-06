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
  - LiDAR and odometry
  - Obstacle detection / recovery
  - Camera signboard recognition as semantic confirmation
        |
        v
Base controller / motor MCU -> motor driver -> drive motors

Physical emergency stop -> independent motor-drive inhibit
```

## 2. Compute placement (preliminary)
A Raspberry Pi is proposed for robot-side applications, voice I/O, camera and interface coordination. An ESP32 or suitable motor-control MCU is proposed for deterministic low-level control. A Windows laptop may host Ollama and optional cloud-model adapters during development. The exact deployment split must be confirmed against the audited hardware and network design.

## 3. Separation of responsibilities
- The concierge interprets questions and proposes a registered destination.
- The college knowledge service answers from approved institutional sources and preserves provenance, retrieval date and validity information.
- The navigation stack owns localization, planning, obstacle avoidance, recovery, movement execution and navigation result reporting.
- The MCU enforces motor command limits, timeout behavior and safe stopping.
- An LLM or cloud service must never directly command wheel PWM or bypass Nav2.

## 4. Destination and building registry
Each registered destination should include a stable ID and canonical name, visitor-friendly aliases, map frame and waypoint/pose, building sign text and optional visual references, approved description and source references, and accessibility/restriction notes. Camera/OCR recognition is a semantic cue for building identity or arrival confirmation, not the sole continuous localization mechanism. Low-confidence or conflicting observations must not cause the robot to guess.

## 5. Conceptual service interfaces
These are design examples, not implemented APIs:
- ask_question(text, language) -> answer, sources, confidence
- search_college_knowledge(query) -> sourced facts
- list_destinations() -> destination registry
- navigate_to(destination_id) -> navigation goal/result
- get_robot_status() -> pose, localization state, battery, safety state
- recognize_building(frame) -> building_id, confidence, evidence
- cancel_navigation()
- request_human_assistance(reason)

Use explicit versioned schemas, timeouts, authentication where appropriate, and defined failure responses.

## 6. Safety contract
- The physical E-stop must inhibit motor drive independently of the application computer, AI host, Wi-Fi and cloud services.
- The MCU must stop drive outputs on command timeout, invalid state or fault.
- Reject malformed, stale, unknown and out-of-range commands.
- Apply conservative speed limits around people.
- Never push through pedestrians or obstacles.
- On localization loss, stop safely and use controlled recovery; request human assistance if unresolved.
- Never announce arrival unless navigation reports success and destination confirmation policy is satisfied.
- On cloud/network loss, preserve safe stopping and local fallback behavior where available.

## 7. Interfaces to finalize
Concierge ↔ college knowledge base; concierge ↔ destination registry; concierge ↔ ROS 2 navigation action interface; ROS 2 base interface ↔ motor MCU; LiDAR, camera, odometry/encoders and IMU ↔ ROS 2; MCU ↔ motor driver and emergency-stop circuit. Record message schemas, frame IDs, update rates, voltage levels, pinouts, timeouts and fault behavior in the relevant interface specifications.
