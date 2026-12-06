# EGSPEC Campus Guidance Robot

An autonomous campus visitor-guidance robot for E.G.S. Pillay Engineering College (EGSPEC), Nagapattinam.

The project combines source-grounded campus information, multilingual voice interaction, building recognition, ROS 2-based navigation and safety-governed mobile robotics.

> **Development status:** This repository is a project documentation and engineering baseline. It does not yet contain a verified end-to-end robot implementation. Planned, implemented, tested and validated features must be kept distinct.

## Start here
1. [Project knowledge base](docs/PROJECT_KNOWLEDGE.md) — requirements and visitor experience.
2. [Project state](docs/PROJECT_STATE.md) — MVP and open decisions.
3. [System architecture](docs/SYSTEM_ARCHITECTURE.md) — concierge, ROS 2/Nav2 and 4WD base-control boundaries.
4. [Preliminary engineering specification](docs/PRELIMINARY_ENGINEERING_SPEC.md) — Rev 0.2 4WD baseline and engineering gates.
5. [4WD base interface](docs/4WD_BASE_INTERFACE.md) — ROS 2-to-drive contract, telemetry and safety states.
5. [Safety requirements](docs/SAFETY.md) — emergency stop, watchdog and public-operation gates.
6. [Engineering log](docs/ENGINEERING_LOG.md) — decisions and test evidence.
7. [Test strategy](docs/TEST_STRATEGY.md) — acceptance tests and evidence format.
8. [Hardware decisions](docs/HARDWARE_DECISIONS.md) — selected 4WD architecture and open procurement gates.
9. [Installation](docs/INSTALLATION.md) — development scaffold setup.
10. [Contribution guide](docs/CONTRIBUTING.md) — branch, review and safety rules.

## Selected mobile-base direction
**4WD with four driven hub-motor wheel modules.** The earlier 2WD plus two-caster Rev 0.1 concept is superseded. Exact hub motors, controllers, steering method, bus voltage, battery and brake strategy remain to be selected and verified. See [Hardware Decisions](docs/HARDWARE_DECISIONS.md).

## Current runnable scaffolds
- `ai-server/`: read-only FastAPI health, destination-list and disconnected-status endpoints, with unit tests. It does not connect to an LLM or robot hardware yet.
- `esp32/`: PlatformIO serial diagnostic firmware. Motor outputs are intentionally disabled.
- `raspberry-pi/ros2/`: workspace plan only; ROS 2 distribution and hardware interfaces must be confirmed before package implementation.

Run the API scaffold using [Installation](docs/INSTALLATION.md).

## Proposed system layers
| Layer | Responsibility |
|---|---|
| Visitor interface | Touchscreen, microphone, speech and speaker |
| Campus concierge | Dialogue, approved knowledge retrieval and destination selection |
| Navigation | ROS 2, Nav2, SLAM/localization, route execution and obstacle handling |
| Perception | LiDAR, IMU, wheel odometry, camera and building sign recognition |
| 4WD base | Four hub-motor drives, wheel feedback, motion MCU and watchdog |
| Safety | Independent E-stop that inhibits all four drives |

The AI concierge may request a registered destination. It must not directly command motor PWM or bypass the navigation stack.

## Repository layout
```text
ai-server/          AI service and model adapters
raspberry-pi/       Robot-side applications, voice, camera and UI
esp32/              Embedded firmware and sensor interfaces
hardware/           Mechanical, electrical and PCB design
navigation/          Maps and destination registry
docs/                Requirements, architecture, design and test records
tests/               Unit and integration tests
assets/               Diagrams and images
```

Empty folders are placeholders until actual implementation files are added.

## Safety
A physical emergency stop must inhibit all four motor drives independently of the AI host, Raspberry Pi, Wi-Fi and cloud services. The embedded controller must stop on command timeout or fault. Validate braking, stability, obstacle handling, electrical protection and battery behavior before public operation.

## Security
Never commit API keys, passwords, access tokens, Wi-Fi credentials, private keys or populated .env files. Use sanitized .env.example files only.

## License
No open-source license has been selected. All rights are reserved by default.
