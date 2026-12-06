# EGSPEC Campus Guidance Robot

An autonomous campus visitor-guidance robot for E.G.S. Pillay Engineering College (EGSPEC), Nagapattinam.

The project combines source-grounded campus information, multilingual voice interaction, building recognition, ROS 2-based navigation and safety-governed mobile robotics.

> **Development status:** This repository is a project documentation and engineering baseline. It does not yet contain a verified end-to-end robot implementation. Planned, implemented, tested and validated features must be kept distinct.

## Start here
1. [Project knowledge base](docs/PROJECT_KNOWLEDGE.md) — consolidated requirements and intended visitor experience.
2. [Project state](docs/PROJECT_STATE.md) — MVP and open decisions.
3. [System architecture](docs/SYSTEM_ARCHITECTURE.md) — concierge, ROS 2/Nav2 and embedded-control boundaries.
4. [Preliminary engineering specification](docs/PRELIMINARY_ENGINEERING_SPEC.md) — design targets and BOM extracted from the Rev 0.1 engineering pack.
5. [Safety requirements](docs/SAFETY.md) — emergency stop, watchdog and public-operation gates.
6. [Engineering log](docs/ENGINEERING_LOG.md) — decisions and test evidence.

## Proposed system layers
| Layer | Responsibility |
|---|---|
| Visitor interface | Touchscreen, microphone, speech and speaker |
| Campus concierge | Dialogue, approved knowledge retrieval and destination selection |
| Navigation | ROS 2, Nav2, SLAM/localization, route execution and obstacle handling |
| Perception | LiDAR, odometry/IMU, camera and building sign recognition |
| Embedded control | ESP32/MCU, motor driver, feedback and watchdog |
| Safety | Independent physical E-stop and deterministic stop behavior |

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

## Design baseline and unresolved choice
The current preliminary engineering baseline is the Rev 0.1 BOM: two independently driven 24 V brushed DC wheels plus two support casters. Older concept presentation material shows a four-hub-motor/two-hoverboard arrangement. These designs conflict and must not be mixed. See [PRELIMINARY_ENGINEERING_SPEC.md](docs/PRELIMINARY_ENGINEERING_SPEC.md).

## Safety
A physical emergency stop must inhibit motor drive independently of the AI host, Raspberry Pi, Wi-Fi and cloud services. The embedded controller must stop on command timeout or fault. Validate braking, stability, obstacle handling, electrical protection and battery behavior before public operation.

## Security
Never commit API keys, passwords, access tokens, Wi-Fi credentials, private keys or populated .env files. Use sanitized .env.example files only.

## License
No open-source license has been selected. All rights are reserved by default.
