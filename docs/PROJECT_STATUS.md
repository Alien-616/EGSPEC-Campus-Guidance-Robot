# Project Status

## Purpose
Develop an autonomous visitor-guidance robot for E.G.S. Pillay Engineering College (EGSPEC).

## Confirmed project direction
- English and Tamil visitor interaction.
- Campus destination guidance.
- Four-wheel mobile platform.
- Raspberry Pi and ESP32-based distributed control concept.
- AI assistant hosted on a Windows laptop using Ollama, with optional cloud model providers.
- Camera-based perception, navigation sensors, visitor touchscreen and remote monitoring are intended capabilities.
- Manual drive mode is to be retained during development.

## Preliminary design targets (not validated)
- 24 V battery architecture.
- 600 x 600 mm base footprint.
- Approximately 1500 mm overall height.
- 60 kg payload target, excluding robot mass.
- Four-hour runtime target.
- Outdoor campus paths and ramps.
- Preliminary budget target: INR 75,000–100,000.

These are design targets, not verified performance. The budget and runtime require a detailed mass, power and supplier-cost analysis.

## Open engineering decisions
- Exact motor model, gearbox, wheel diameter, rated current and stall current.
- Gross vehicle mass, axle loads, centre of gravity and tipping margin.
- Ramp grade, target speed, braking distance and duty cycle.
- Motor driver selection based on measured/validated stall current.
- Battery chemistry, capacity, BMS, fuse ratings and charging/docking design.
- LiDAR and 3D depth-camera selection and outdoor performance.
- Exact TFT controller and interface.
- Navigation stack, map format and localization strategy.
- Network protocol and command watchdog design.

## Verification labels
Use these labels in issues and documentation:
- **Planned:** intended but not implemented.
- **In progress:** implementation has started.
- **Implemented:** code or hardware exists.
- **Tested:** test procedure and results are recorded.
- **Validated:** acceptance criteria have been met under documented conditions.

Do not use Tested or Validated without evidence.
