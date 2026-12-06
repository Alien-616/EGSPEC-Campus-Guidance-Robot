# System Architecture

## Proposed topology

```text
Windows laptop
  ├── Ollama local model / optional cloud model gateway
  └── AI application API
          │ Wi-Fi (application protocol to be specified)
          ▼
Raspberry Pi
  ├── Voice input/output
  ├── Camera and perception interface
  ├── Visitor touchscreen / robot-eye display
  ├── Navigation and localization coordinator
  └── Safe high-level command client
          │ USB serial or UART (to be finalized)
          ▼
ESP32
  ├── Motor-control state machine
  ├── Sensor acquisition
  ├── Dabble/manual mode integration
  ├── Command validation and watchdog
  └── Motor-driver interface
          │
          ▼
External motor driver → Four drive motors
          
Physical emergency stop → independent motor-power interruption
```

## Responsibility boundaries

### Windows AI host
Hosts the local language model and optional cloud-provider adapters. It may interpret visitor requests and return structured intent, but it must not directly control motor outputs.

### Raspberry Pi
Coordinates robot-side applications, voice, camera, UI and navigation. It validates high-level destinations and sends bounded commands to the embedded controller.

### ESP32
Owns deterministic low-level control. It validates command type, range, freshness and operating state. A watchdog timeout, emergency-stop input or fault must transition the drive system to a safe stopped state.

## Command safety contract
- Use a documented, versioned message schema.
- Accept only allowlisted commands.
- Reject malformed, stale, out-of-range and unknown commands.
- Enforce speed, acceleration and command-duration limits in the embedded controller.
- Require explicit enable/armed state before motion.
- Stop on communication loss.
- Keep emergency-stop operation independent of AI, Raspberry Pi, Wi-Fi and cloud services.

## Interfaces to finalize
- Laptop ↔ Raspberry Pi: transport, authentication, API schema and reconnect policy.
- Raspberry Pi ↔ ESP32: USB serial/UART protocol, baud rate, framing, checksum and watchdog timing.
- ESP32 ↔ motor driver: logic levels, PWM frequency, direction and fault feedback.
- Sensors ↔ Pi/ESP32: bus allocation, voltage compatibility and update rates.

This is a proposed architecture, not a completed integration.
