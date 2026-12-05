# 🌱 TerraPulse — Intelligent Soil Monitoring System

An IoT-based smart soil monitoring platform that collects environmental and soil sensor readings through an ESP32, processes the data using a Python FastAPI backend, stores readings in MySQL, and visualizes monitoring data through a web dashboard.
<p align="center">
  <img src="assets/terrapulse-project.jpeg"
       alt="TerraPulse Smart Soil Monitoring System"
       width="800">
</p>

**ESP32 | Arduino C++ | Python | FastAPI | MySQL | JavaScript**

## 🚀 Project Overview

TerraPulse is designed to provide a centralized platform for monitoring soil and environmental conditions using IoT technology.

The system integrates hardware sensors with a backend API and relational database to collect, transmit, store, and visualize sensor readings.

The architecture supports future integration of additional soil parameters, including soil temperature, pH, and electrical conductivity (EC).

## ✨ Key Features

- **IoT-Based Data Collection:** ESP32 collects sensor readings and transmits them to the backend.
- **Environmental Monitoring:** Measures air temperature and humidity using DHT11.
- **Soil Moisture Monitoring:** Collects soil moisture readings using an analog moisture sensor.
- **REST API:** FastAPI provides endpoints for receiving and retrieving sensor data.
- **MySQL Database:** Stores timestamped sensor readings for historical monitoring.
- **Interactive Dashboard:** Visualizes monitoring data using Chart.js.
- **API Authentication:** Protects device data submission using an API key.
- **Docker Support:** Includes a Dockerfile for backend deployment.
- **Extensible Architecture:** Supports future integration of additional soil sensors.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Microcontroller | ESP32 |
| Firmware | Arduino C++ |
| Backend | Python, FastAPI |
| Database | MySQL 8+ |
| ORM | SQLAlchemy |
| Database Driver | PyMySQL |
| Frontend | HTML, CSS, JavaScript |
| Data Visualization | Chart.js |
| Communication | HTTP REST API |
| Deployment | Docker |

## 📂 Project Structure

```text
TerraPulse/
│
├── app/
│   ├── static/
│   │   ├── dashboard.js
│   │   ├── index.html
│   │   └── style.css
│   │
│   └── main.py
│
├── database/
│   └── init_db.sql
│
├── esp32_firmware/
│   └── esp32_soil_monitor.ino
│
├── .env.example
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
└── requirements.txt
```

## 🏗️ System Architecture

```text
       SOIL & ENVIRONMENTAL SENSORS
                    |
                    v
                  ESP32
                    |
                    | Wi-Fi / HTTP POST
                    v
             FastAPI Backend
                    |
             SQLAlchemy ORM
                    |
                    v
              MySQL Database
                    |
                    | REST API
                    v
             Web Dashboard
                    |
                    v
          Data Visualization
```

## 📡 Hardware Components

| Component | Purpose |
|---|---|
| ESP32 | Main microcontroller and Wi-Fi communication |
| DHT11 | Air temperature and humidity measurement |
| Soil Moisture Sensor | Soil moisture measurement |
| RS485 Interface | Required for compatible RS485/Modbus soil probes |

### Hardware Implementation Note

The current firmware is a starter implementation that transmits DHT11 readings and an example analog soil moisture reading.

Soil temperature, pH, and EC are reserved for future sensor integration and are currently stored as nullable database fields.

A compatible multi-parameter probe and its required communication interface must be configured before collecting these measurements.

Never connect a 5V analog output directly to an ESP32 ADC pin.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/TerraPulse.git
cd TerraPulse
```

### 2. Create the MySQL Database

1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Open `database/init_db.sql`.
4. Execute the SQL script.
5. Verify that `smart_soil_db` and `sensor_readings` exist.

### 3. Configure Python Environment

Install Python 3.11 or 3.12.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create the environment file:

```powershell
copy .env.example .env
```

Configure your database connection and API key in `.env`:

```env
DATABASE_URL=mysql+pymysql://root:MyPassword@127.0.0.1:3306/smart_soil_db

DEVICE_API_KEY=your_private_random_api_key
```

**Important:** Never upload `.env` or expose your database credentials and API keys on GitHub.

### 5. Start the FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Available services:

| Service | URL |
|---|---|
| Web Dashboard | http://127.0.0.1:8000 |
| API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| GET | `/api/readings/latest` | Retrieve latest sensor reading |
| GET | `/api/readings?limit=100` | Retrieve historical readings |
| POST | `/api/readings` | Submit new sensor readings |

**Authentication:** The POST endpoint requires an `X-API-Key` request header containing the configured device API key.

Example request:

```json
{
  "air_temperature_c": 29.4,
  "air_humidity_pct": 70,
  "soil_moisture_pct": 48
}
```

## 🔧 ESP32 Firmware Setup

Install these libraries through Arduino IDE Library Manager:

- DHT sensor library by Adafruit
- Adafruit Unified Sensor
- ArduinoJson by Benoit Blanchon

Configure the following in `esp32_soil_monitor.ino`:

- Wi-Fi SSID
- Wi-Fi password
- Backend server URL
- Device API key

For local testing, use your computer's LAN IPv4 address instead of `localhost`.

Example:

```cpp
SERVER_URL = "http://192.168.1.10:8000/api/readings";
```

Ensure the ESP32 and computer are connected to the same Wi-Fi network.

## 🗄️ Database Design

The `sensor_readings` table stores timestamped monitoring data.

| Field | Description |
|---|---|
| Timestamp | Date and time of data collection |
| Air Temperature | Environmental temperature |
| Air Humidity | Environmental humidity |
| Soil Temperature | Soil temperature (nullable) |
| Soil Moisture | Soil moisture percentage |
| Soil pH | Soil acidity/alkalinity (nullable) |
| Soil EC | Soil electrical conductivity (nullable) |

Nullable fields allow additional sensors to be integrated progressively without inventing unavailable measurements.

## 🐳 Docker Deployment

The project includes a Dockerfile for containerizing the FastAPI backend.

Before deployment:

1. Configure the production database connection.
2. Set `DATABASE_URL` and `DEVICE_API_KEY` as server environment variables.
3. Ensure the application server can securely access MySQL.
4. Configure the hosting platform's application port.
5. Use HTTPS for public communication.

Never expose MySQL port 3306 to the entire public internet.

## 🔮 Future Improvements

- Integration of multi-parameter soil sensors.
- Soil temperature, pH, and EC monitoring.
- AI/ML-based soil condition analysis and prediction.
- ML-based anomaly detection and time-series forecasting.
- Historical analytics and advanced data visualization.
- Sensor calibration and validation.
- Automated irrigation recommendations.
- Cloud-based IoT deployment.
- Multi-device monitoring and management.
- Data-driven smart agriculture solutions.

## 🎯 Project Goals

TerraPulse aims to demonstrate how embedded systems, IoT communication, backend engineering, database technologies, and web-based visualization can work together to build a scalable smart agriculture monitoring platform.

## 👨‍💻 Project Contributors

**Waliul Islam Nabil**  
Project Maintainer & Developer  
Information and Communication Engineering (ICE)  
Daffodil International University

**Khandakar Nafis Hasnain Rami**  
Project Collaborator

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

⭐ If you find this project interesting, consider giving it a star!
