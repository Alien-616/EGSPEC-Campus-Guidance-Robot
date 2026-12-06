# EGSPEC Campus Guidance Robot

An autonomous campus visitor-guidance robot for E.G.S. Pillay Engineering College (EGSPEC).

The project is intended to combine voice-based visitor assistance, campus navigation, perception, safe mobile-robot control, and a visitor-facing interface.

> **Development status:** This repository is the project workspace and documentation baseline. It does not yet represent a completed or safety-validated robot. Features must be marked implemented only after code, hardware integration, and tests are available.

## Project goals

- Provide visitor guidance in English and Tamil.
- Help visitors find campus buildings and facilities.
- Support autonomous navigation, localization, mapping, and obstacle avoidance.
- Provide camera-based perception and a visitor touchscreen.
- Retain a manual drive mode for supervised testing.
- Provide a maintainable AI assistant interface with local/cloud model options.
- Support remote status monitoring and diagnostics.
- Ensure motor safety independently of AI or network availability.

## System overview

| Subsystem | Intended responsibility |
|---|---|
| Windows AI host | Local Ollama inference and optional cloud-model gateway |
| Raspberry Pi | Robot-side application, voice I/O, camera, UI and navigation coordination |
| ESP32 | Real-time motor/sensor interface, manual-control integration and safety watchdog |
| Mobility platform | Four-wheel drive, power system, chassis and mechanical structure |
| Navigation sensors | LiDAR/depth camera, encoders, IMU and proximity sensing |
| User interface | Visitor touchscreen, robot-eye display and desktop monitoring interface |

The exact interfaces, sensor models, motor drivers, power distribution and software protocols must be confirmed in the engineering design documents before implementation.

## Repository layout

```text
ai-server/          AI gateway and model integration
raspberry-pi/       Robot-side application, voice, camera, UI and navigation
esp32/              Embedded control and sensor firmware
hardware/           Mechanical, electrical, PCB and wiring design
navigation/          Mapping, localization and obstacle-avoidance modules
docs/                Project, architecture, installation and test documentation
tests/               Unit, integration and hardware-in-the-loop tests
assets/               Project images, renders and diagrams
```

Folders may contain planning placeholders until corresponding implementation is committed.

## Safety principles

1. A physical emergency stop must remove motor-drive power independently of software.
2. The ESP32 must stop the motors on communication timeout or invalid command.
3. AI-generated text must never be translated directly into unrestricted PWM or motor-driver signals.
4. Motion commands must use a validated, allowlisted protocol with speed and duration limits.
5. Test drive systems with wheels raised and current-limited supplies before floor testing.
6. Validate braking, stability, ramp capability, payload, thermal performance and battery protection before public operation.

## Development status

See [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) for the distinction between confirmed project direction, planned work and verified implementation.

## Getting started

This repository currently contains the documentation baseline. Setup instructions for each software component will be added alongside its actual source code. Do not assume that a subsystem is operational merely because its folder exists.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Use issues for design decisions, bugs and tasks. Submit changes through focused branches and pull requests where practical.

## Security

- Never commit API keys, passwords, access tokens, Wi-Fi credentials, private keys or populated `.env` files.
- Use local environment variables or an approved secret manager.
- Commit only sanitized configuration examples such as `.env.example`.
- Report security issues privately to the repository owner.

## License

No open-source license has been selected. All rights are reserved by default; do not assume permission to reuse or redistribute this project.
