CREATE DATABASE IF NOT EXISTS smart_soil_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE smart_soil_db;

CREATE TABLE IF NOT EXISTS sensor_readings (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    air_temperature_c FLOAT NULL,
    air_humidity_pct FLOAT NULL,
    soil_temperature_c FLOAT NULL,
    soil_moisture_pct FLOAT NULL,
    soil_ph FLOAT NULL,
    soil_ec_ms_cm FLOAT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_sensor_readings_created_at (created_at)
);
