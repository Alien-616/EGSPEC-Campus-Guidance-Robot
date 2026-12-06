# Campus Guide Robot — Project Knowledge Base

**Institution:** E.G.S. Pillay Engineering College, Nagapattinam, Tamil Nadu  
**Source:** Consolidated project knowledge file supplied in the Campus Robot Project  
**Last consolidated in source:** 22 October 2026  
**Status:** Requirements and preliminary architecture documented; implementation status not independently audited.

## 1. Project vision

Build a real-time, interactive, autonomous mobile campus guide robot that functions as a robotic receptionist for E.G.S. Pillay Engineering College.

The robot is intended to:
- Navigate autonomously within a defined campus area.
- Detect and avoid people and obstacles safely.
- Identify known buildings using signboards and distinctive visual appearance.
- Answer questions from parents, prospective students, visitors and guests.
- Listen through a microphone and speak through a speaker.
- Explain courses, departments, facilities, placements, sports, rankings, innovation support, laboratories, student projects and other verified institutional information.
- Escort visitors to destinations, confirm arrival and handle uncertainty safely.
- Use the official college website and approved institutional documents as sources for a curated, source-aware knowledge base.

This is a complete autonomous service-robot goal, not merely a chatbot on a wheeled platform.

## 2. Visitor workflow

1. Greet the visitor and ask how to help.
2. Receive a question by speech or interface.
3. Convert speech to text.
4. Retrieve relevant facts from the verified college knowledge base.
5. Answer through the speaker.
6. Confirm the requested destination before escorting.
7. Let the navigation system plan and execute a safe route.
8. Use map localization, obstacle sensing and camera-based building/sign recognition as complementary signals.
9. Confirm arrival only after navigation and destination checks.
10. Ask whether further assistance is needed.

## 3. Core requirements

### Autonomous mobility
- Map the intended operating area.
- Navigate between registered waypoints/buildings.
- Avoid static and moving obstacles, including pedestrians.
- Support safe stopping, pause/resume and cancel-goal behavior.
- Detect localization loss, blocked paths and navigation timeouts.
- Use conservative speeds around people.
- Include a physical emergency stop and motor watchdog.
- Never allow an LLM or cloud service to directly command wheel PWM.

### Building recognition
- Preferred camera: USB camera.
- Recognize building signboards and distinctive building appearance.
- Use OCR for registered sign text where practical.
- Maintain a registry of buildings, aliases, sign text, visual references, map coordinates/waypoints and approved descriptions.
- Use vision as a semantic landmark cue or destination confirmation, not as the sole continuous localization source.
- If confidence is low or observations conflict with the map, follow the navigation safety policy, retry observation and request assistance when necessary.

### Receptionist and voice interaction
- Microphone input and speaker output.
- Speech-to-text, dialogue management, retrieval from trusted information and text-to-speech.
- Natural questions and follow-ups.
- Clearly disclose unavailable or stale information; do not fabricate placement figures, rankings, fees or achievements.
- Consider Tamil and English; validate other language requirements with real visitors.
- Handle noisy environments, interruptions and requests to stop.

### College knowledge service
Potential categories: courses/departments, admissions, placements/career support, laboratories/facilities, sports, rankings/accreditation, innovation support, student projects, office locations/timings, campus map and accessible routes.

Use official college website content and approved documents. Store source URL/document, retrieval date and validity date where relevant. Date and verify placement/ranking claims. Escalate sensitive, uncertain or unavailable questions to staff.

## 4. Preliminary architecture

**Visitor interface:** microphone, speech-to-text, dialogue manager, retrieval-augmented answering, text-to-speech, speaker and optional touchscreen.

**Robot autonomy:** ROS 2, Nav2, SLAM Toolbox, AMCL where appropriate, 2D LiDAR, USB camera, wheel encoder/odometry and navigation safety behaviors.

**Low-level control:** ESP32 or suitable motor-control MCU, compatible multi-wheel motor controllers, wheel feedback where available, command watchdog and physical emergency-stop mechanism.

**Data/integration:** building/destination registry, college knowledge base, dialogue API, navigation action interface and logs/diagnostics.

The concierge proposes a registered destination. The navigation stack owns localization, planning, obstacle avoidance and movement. The low-level controller enforces command limits and timeout safety. AI must not bypass Nav2 or issue direct motor commands.

### Selected mobile-base direction (decision recorded 2026-12-06)

The project owner selected a **4WD platform with four driven hub-motor wheel modules**. This supersedes the earlier 2WD plus two-caster concept. Exact hub-motor models, controller topology, steering method, bus voltage, battery and brake strategy remain unverified. Do not reuse the old 2WD motor torque, RPM, wheel or battery figures as 4WD specifications. See `docs/PRELIMINARY_ENGINEERING_SPEC.md` and `docs/HARDWARE_DECISIONS.md`.

### Localization

- Use SLAM to create a map during setup.
- Use AMCL or suitable map-based localization on a known map where appropriate.
- Use LiDAR and odometry as primary localization inputs where supported.
- Use camera-based building/sign recognition as a semantic landmark cue or destination confirmation.
- GNSS may be considered for outdoor areas, but should not be the primary indoor localization mechanism.
- Outdoor operation requires separate tests for lighting, uneven ground, weather, GNSS reliability and pedestrian/vehicle interaction.

## 5. Conceptual software interfaces

These are design examples, not claims of implemented APIs:
- ask_question(text, language) -> answer, sources, confidence
- search_college_knowledge(query) -> sourced facts
- list_destinations() -> destination registry
- navigate_to(destination_id) -> navigation goal/result
- get_robot_status() -> pose, localization state, battery, safety state
- recognize_building(frame) -> building_id, confidence, evidence
- cancel_navigation()
- request_human_assistance(reason)

## 6. Failure handling and safety

| Condition | Required behavior |
|---|---|
| Person/obstacle blocks route | Slow/stop and allow navigation recovery; never push through people |
| Localization unreliable | Stop safely, attempt controlled recovery and request help if unresolved |
| Unknown/ambiguous building sign | Do not guess; gather another observation or ask staff |
| Unverified visitor question | Explain uncertainty and refer to an official source/staff |
| Network/cloud AI unavailable | Preserve safe navigation/stop behavior; use local fallback if available |
| Speech recognition fails | Ask visitor to repeat, use screen or offer staff assistance |
| Navigation goal fails | Explain the issue; do not falsely claim arrival |
| Motor command stream times out | MCU watchdog stops motor drive |
| Emergency stop activated | Immediately inhibit motion and require deliberate reset |
| Battery low | Use return-to-safe/dock behavior only after that behavior is implemented and tested |

Safety must not depend on a language model or internet connectivity.

## 7. Recommended MVP

1. Survey a small, bounded campus operating area.
2. Identify safe routes, restricted areas, ramps, doorways and pedestrian patterns.
3. Audit and assemble the four-wheel base, compatible motor controllers, compute, LiDAR, USB camera, audio, power system and E-stop.
4. Implement and test manual wheel control and watchdog safety.
5. Bring up ROS 2 and the 4WD base interface.
6. Create a map and verify localization.
7. Configure Nav2 and demonstrate controlled point-to-point navigation.
8. Register three buildings/destinations and waypoints.
9. Implement signboard recognition/OCR and a building registry.
10. Implement a small source-verified college FAQ.
11. Integrate speech I/O and destination selection.
12. Demonstrate greet → answer → confirm destination → navigate → confirm arrival.
13. Test pedestrians, blocked paths, lighting, speech noise, wrong destinations, localization loss, network failure and E-stop.
14. Expand only after repeatable performance.

## 8. Phased roadmap

- **Phase 0 — Evidence/hardware audit:** inventory hardware, software, repositories and contributors; record exact compute, OS, ROS 2, camera, LiDAR, four wheel modules, controllers, battery and E-stop.
- **Phase 1 — 4WD mobile base:** identify motor/controller interfaces, design safe power distribution, implement wheel control/feedback, teleoperation, odometry, timeout and E-stop.
- **Phase 2 — Mapping/navigation:** LiDAR, mapping, localization, Nav2, obstacle avoidance and recovery.
- **Phase 3 — Building recognition:** camera calibration, signboard dataset, OCR/vision, confidence thresholds and destination registry.
- **Phase 4 — College concierge:** approved source ingestion, knowledge base, provenance, speech recognition, TTS and visitor dialogue.
- **Phase 5 — Integrated escort:** connect destination IDs to Nav2 goals; verify arrival and end-to-end behavior.
- **Phase 6 — Pilot/expansion:** supervised trials, feedback, metrics, more buildings, languages and operating procedures.

## 9. Verification metrics

Track navigation goal success, localization recovery, obstacle-stop behavior, near misses, building recognition precision, destination selection accuracy, factual answer accuracy/source coverage, speech recognition in campus noise, end-to-end escort completion, response latency, battery endurance, E-stop/watchdog results, visitor satisfaction and staff escalation.

Do not claim metrics until measured under documented test conditions.

## 10. Engineering discipline

Audit before action; prioritize evidence over opinion; inspect the repository before modifying code; keep architecture, implementation and tests aligned; record decisions, versions, test conditions and failures; do not label features implemented/working without evidence; prefer a small reliable prototype over an unvalidated full-campus deployment.

## 11. Known unknowns

Exact wheel modules and controllers; steering method; chassis CAD and load analysis; battery voltage/capacity/BMS; brake and E-stop implementation; compute board/OS; LiDAR and camera models; microphone/speaker/display; campus map/routes/restricted areas; approved college sources; budget, schedule and acceptance criteria remain to be verified.

**Status statement:** The 4WD architecture direction has been selected, but the robot's mechanical, electrical, embedded, navigation and concierge implementations have not been verified as a complete working system.
