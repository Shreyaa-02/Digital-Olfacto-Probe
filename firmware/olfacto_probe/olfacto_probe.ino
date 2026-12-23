// Digital Olfacto-Probe: reads five MOS gas sensors on an Arduino Nano 33 BLE Sense
// and prints one CSV line over serial every 5 seconds.
// Column order: MQ3, MQ7, MQ2, MQ135, MICS

const int SENSOR_PINS[] = {A0, A1, A2, A3, A4};
const int NUM_SENSORS = 5;

void setup() {
  Serial.begin(9600);
  for (int i = 0; i < NUM_SENSORS; i++) {
    pinMode(SENSOR_PINS[i], INPUT);
  }
  Serial.println("Setup complete. Starting sensor readings...");
}

void loop() {
  for (int i = 0; i < NUM_SENSORS; i++) {
    Serial.print(analogRead(SENSOR_PINS[i]));
    if (i < NUM_SENSORS - 1) Serial.print(",");
  }
  Serial.println();
  delay(5000);
}
