#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include "DHT.h"

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* SERVER_URL = "https://YOUR-SERVER-DOMAIN/api/readings";
const char* DEVICE_API_KEY = "YOUR_DEVICE_API_KEY";

#define DHT_PIN 4
#define DHT_TYPE DHT11
#define SOIL_MOISTURE_ADC 34
DHT dht(DHT_PIN, DHT_TYPE);

unsigned long lastSend = 0;
const unsigned long SEND_INTERVAL_MS = 30000;

void connectWiFi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Connecting");
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print("."); }
  Serial.println("\nWi-Fi connected");
}

float readMoisturePercent() {
  int raw = analogRead(SOIL_MOISTURE_ADC);
  // Calibrate these two values using your actual sensor and soil.
  const int dryValue = 3200;
  const int wetValue = 1400;
  float pct = (float)(dryValue - raw) * 100.0 / (dryValue - wetValue);
  return constrain(pct, 0.0, 100.0);
}

void sendReading() {
  if (WiFi.status() != WL_CONNECTED) connectWiFi();
  float airT = dht.readTemperature();
  float airH = dht.readHumidity();
  StaticJsonDocument<256> doc;
  if (!isnan(airT)) doc["air_temperature_c"] = airT;
  if (!isnan(airH)) doc["air_humidity_pct"] = airH;
  doc["soil_moisture_pct"] = readMoisturePercent();

  // Do not fabricate these values. Add correct sensor/interface code later.
  doc["soil_temperature_c"] = nullptr;
  doc["soil_ph"] = nullptr;
  doc["soil_ec_ms_cm"] = nullptr;

  String body; serializeJson(doc, body);
  HTTPClient http; http.begin(SERVER_URL);
  http.addHeader("Content-Type", "application/json");
  http.addHeader("X-API-Key", DEVICE_API_KEY);
  int code = http.POST(body);
  Serial.printf("HTTP status: %d\n", code);
  Serial.println(http.getString());
  http.end();
}

void setup() {
  Serial.begin(115200); analogReadResolution(12); dht.begin(); connectWiFi();
}
void loop() {
  if (millis() - lastSend >= SEND_INTERVAL_MS) { lastSend = millis(); sendReading(); }
}
