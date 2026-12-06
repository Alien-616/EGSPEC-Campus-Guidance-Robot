# Project Status

## Purpose
Develop an autonomous visitor-guidance robot for E.G.S. Pillay Engineering College (EGSPEC), Nagapattinam.

## Confirmed project direction
- English and Tamil visitor interaction.
- Campus destination guidance and visitor escort.
- **Four-wheel-drive (4WD) platform with four driven hub-motor wheel modules** — selected architecture baseline.
- Raspberry Pi and ESP32/suitable motor-control MCU distributed-control concept.
- Windows laptop may host Ollama/local AI during development, with optional cloud model providers.
- Camera-based building/signboard recognition, navigation sensors, visitor touchscreen and remote monitoring are intended capabilities.
- Manual drive mode is to be retained during development.
- AI must not directly control motor PWM or bypass the navigation stack.

## Preliminary targets — not validated
- Approx. 600 × 600 mm base footprint.
- Approx. 1500 mm overall height.
- 60 kg payload target, excluding robot mass.
- Four-hour runtime target.
- Campus paths and ramps; exact operating envelope to be surveyed.
- ₹75,000–₹1,00,000 earlier budget target; this must be re-estimated for four hub motors and controllers.
- 24 V was previously discussed but is not approved for the selected hub motors until datasheets establish compatibility.

These are project targets, not verified performance, ratings or procurement specifications.

## 4WD architecture status
The four-wheel-drive direction is selected. The exact hub motor model, controller topology, steering method, wheel dimensions, electrical bus voltage, battery, brake strategy and wiring are not yet selected or verified. Do not use the superseded 2WD motor torque, RPM, wheel or battery assumptions as 4WD specifications.

## Open engineering decisions
- Four hub motor part numbers, rated/peak current, torque-speed curves and feedback interfaces.
- Steering method and wheel-speed control/mixing.
- Motor controller topology and compatibility.
- Gross vehicle mass, payload distribution, wheel loads, center of gravity and tip margin.
- Ramp grade, target speed, braking distance and duty cycle.
- Battery chemistry, voltage, capacity, BMS, charger and protection.
- Independent E-stop, contactor, fuses, wiring and fault response.
- LiDAR/camera/IMU models and mounting.
- Raspberry Pi OS and ROS 2 distribution.
- Campus map, routes, restricted areas and safe operating envelope.
- Revised supplier-backed BOM and budget.

## Verification labels
- **Planned:** intended but not implemented.
- **In progress:** implementation has started.
- **Implemented:** code or hardware exists.
- **Tested:** test procedure and results are recorded.
- **Validated:** acceptance criteria have been met under documented conditions.

Do not use Tested or Validated without evidence.
