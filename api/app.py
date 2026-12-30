from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
from pathlib import Path

app = Flask(__name__)
CORS(app)


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "sensor_data.db"
DASHBOARD_DIR = BASE_DIR / "dashboard"


def get_database_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Dashboard
@app.route("/monitor")
def monitor():
    return send_from_directory(
        str(DASHBOARD_DIR),
        "index.html"
    )


# API home
@app.route("/")
def home():
    return jsonify({
        "message": "Edge-Based IoT Monitoring API is running!",
        "status": "success"
    })


# Health check
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "Edge Gateway API"
    })


# All sensor readings
@app.route("/readings")
def get_readings():
    connection = get_database_connection()

    readings = connection.execute(
        "SELECT * FROM sensor_readings ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(row) for row in readings])


# Abnormal readings
@app.route("/alerts")
def get_alerts():
    connection = get_database_connection()

    alerts = connection.execute("""
        SELECT * FROM sensor_readings
        WHERE status != 'Normal'
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in alerts])


# Latest sensor reading
@app.route("/readings/latest")
def get_latest_reading():
    connection = get_database_connection()

    reading = connection.execute("""
        SELECT * FROM sensor_readings
        ORDER BY id DESC
        LIMIT 1
    """).fetchone()

    connection.close()

    if reading is None:
        return jsonify({
            "message": "No readings available"
        }), 404

    return jsonify(dict(reading))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )