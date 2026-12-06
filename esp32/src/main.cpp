#include <Arduino.h>

// SAFE DIAGNOSTIC SCAFFOLD ONLY.
// No motor pins are configured and no motor outputs are enabled.
constexpr uint32_t SERIAL_BAUD = 115200;
constexpr uint32_t STATUS_INTERVAL_MS = 1000;

void setup() {
  Serial.begin(SERIAL_BAUD);
  delay(200);
  Serial.println();
  Serial.println("EGSPEC Campus Robot ESP32");
  Serial.println("MODE=SAFE_DIAGNOSTIC");
  Serial.println("MOTION_OUTPUTS=DISABLED");
  Serial.println("Configure verified hardware and safety interface before motion firmware.");
}

void loop() {
  static uint32_t last_status = 0;
  const uint32_t now = millis();
  if (now - last_status >= STATUS_INTERVAL_MS) {
    last_status = now;
    Serial.println("STATUS=ALIVE;MOTION=DISABLED;FAULT=NOT_CONFIGURED");
  }
  delay(10);
}
