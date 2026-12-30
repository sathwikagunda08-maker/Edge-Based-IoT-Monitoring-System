
import sqlite3
from pathlib import Path

# Database location
DB_PATH = Path(__file__).parent / "sensor_data.db"


def create_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL NOT NULL,
            humidity REAL NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database and sensor_readings table ready!")


def save_sensor_data(data):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO sensor_readings
        (temperature, humidity, timestamp, status)
        VALUES (?, ?, ?, ?)
    """, (
        data["temperature"],
        data["humidity"],
        data["timestamp"],
        data["status"]
    ))

    connection.commit()
    connection.close()

    print("Sensor reading saved to SQLite database!")


def get_all_readings():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM sensor_readings
        ORDER BY id DESC
    """)

    readings = cursor.fetchall()

    connection.close()
    return readings


if __name__ == "__main__":
    create_database()

    readings = get_all_readings()

    print("\n--- STORED SENSOR READINGS ---")

    for reading in readings:
        print(reading)

    print("\nTotal readings stored:", len(readings))
