import json
import time
import os
from datetime import datetime

import paho.mqtt.client as mqtt

from database.database import create_database, save_sensor_data


# MQTT Configuration
BROKER = os.getenv("MQTT_BROKER", "localhost")
PORT = 1883
TOPIC = "iot/sensor/data"


def process_sensor_data(data):
    start_time = time.perf_counter()

    try:
        temperature = float(data["temperature"])
        humidity = float(data["humidity"])

        if not (0 <= temperature <= 60):
            print("WARNING: Invalid temperature!")
            return

        if not (0 <= humidity <= 100):
            print("WARNING: Invalid humidity!")
            return

        processed_data = {
            "temperature": temperature,
            "humidity": humidity,
            "timestamp": data.get(
                "timestamp",
                datetime.now().isoformat()
            ),
            "status": "Normal"
        }

        if temperature > 40:
            processed_data["status"] = "High Temperature Alert"

        if humidity > 80:
            processed_data["status"] = "High Humidity Alert"

        print("\n--- EDGE GATEWAY ---")
        print("Processed Data:", json.dumps(processed_data, indent=2))

        save_sensor_data(processed_data)

        processing_time = (
            time.perf_counter() - start_time
        ) * 1000

        print(f"Processing Time: {processing_time:.2f} ms")

    except (KeyError, ValueError, TypeError) as error:
        print("Invalid sensor data:", error)


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Edge Gateway connected to MQTT broker!")
        client.subscribe(TOPIC)
        print("Subscribed to:", TOPIC)
    else:
        print("MQTT connection failed:", reason_code)


def on_disconnect(
    client,
    userdata,
    disconnect_flags,
    reason_code,
    properties
):
    if reason_code != 0:
        print("WARNING: MQTT broker disconnected unexpectedly!")
        print("Waiting for automatic reconnection...")
    else:
        print("MQTT client disconnected.")


def on_message(client, userdata, message):
    try:
        data = json.loads(message.payload.decode("utf-8"))
        process_sensor_data(data)

    except json.JSONDecodeError:
        print("Received invalid JSON message.")


# MQTT Client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.reconnect_delay_set(
    min_delay=1,
    max_delay=30
)

client.on_connect = on_connect
client.on_disconnect = on_disconnect
client.on_message = on_message


if __name__ == "__main__":
    create_database()

    print("Starting Edge Gateway...")
    print("MQTT Broker:", BROKER)

    try:
        client.connect(BROKER, PORT, 60)
        client.loop_forever()

    except KeyboardInterrupt:
        print("\nStopping Edge Gateway...")
        client.disconnect()

    except Exception as error:
        print("Edge Gateway error:", error)