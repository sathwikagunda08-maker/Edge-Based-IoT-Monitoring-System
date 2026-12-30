# Edge-Based IoT Monitoring System

### Real-Time Sensor Monitoring Dashboard

**Developed by: Sathwika Gunda**

An Edge-Based IoT Monitoring System that simulates temperature and humidity sensors, processes sensor data through an edge gateway, detects abnormal readings, and provides real-time monitoring through a web dashboard.

## Overview

This project demonstrates an IoT monitoring architecture using MQTT communication, Python-based edge processing, SQLite database storage, Flask REST APIs, and Docker containerization.

Simulated sensor readings are transmitted to an MQTT broker. The edge gateway validates and processes the incoming data, identifies abnormal temperature and humidity values, and stores the readings locally.

A Flask-based dashboard and REST APIs allow users to monitor sensor readings and alerts.

## Key Features

- Simulated IoT temperature and humidity sensors.
- Real-time MQTT-based sensor communication.
- Python-based edge gateway for local data processing.
- Sensor data validation.
- Threshold-based temperature and humidity alerts.
- SQLite database for persistent storage.
- Flask REST APIs for sensor data retrieval.
- Live monitoring dashboard.
- Automatic MQTT reconnection handling.
- Sensor processing time measurement.
- Docker-based multi-container deployment.

## Architecture

```text
IoT Sensor Simulator
        |
        | MQTT
        v
   Mosquitto Broker
        |
        v
   Edge Gateway
        |
        | Data Validation
        | Threshold Detection
        | Processing Time
        v
    SQLite Database
        |
        v
     Flask API
        |
        v
 Monitoring Dashboard