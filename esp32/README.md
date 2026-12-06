# ESP32 Low-Level Controller

Safe firmware scaffold only. Confirm board, motor driver, motor voltage/current, encoder, pin map and E-stop circuit before implementation.

Required behavior: startup motion inhibit; validated command framing/sequence; bounded speed and acceleration; command watchdog/fault latch; encoder feedback; independent E-stop hardware inhibit; deliberate reset after safety fault.

Do not treat a software GPIO as a substitute for a hardware-rated E-stop.
