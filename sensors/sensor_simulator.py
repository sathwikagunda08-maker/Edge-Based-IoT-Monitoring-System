
import time
import json
import random
from datetime import datetime
import paho.mqtt.client as mqtt


BROKER = "localhost"
PORT = 1883
TOPIC = "iot/sensor/data"


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

print("Connecting to MQTT broker...")

client.connect(BROKER, PORT, 60)
client.loop_start()

print("Connected! Sending sensor readings...")


try:
    while True:
        sensor_data = {
            "temperature": round(random.uniform(20, 45), 2),
            "humidity": round(random.uniform(30, 90), 2),
            "timestamp": datetime.now().isoformat()
        }

        message = json.dumps(sensor_data)

        client.publish(TOPIC, message)

        print("Published:", message)

        time.sleep(3)

except KeyboardInterrupt:
    print("\nStopping sensor simulator...")

finally:
    client.loop_stop()
    client.disconnect()
    print("Disconnected from MQTT broker.")
