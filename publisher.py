import paho.mqtt.client as mqtt
import json
import time
import random

# Connect to the broker running on this computer
BROKER = "localhost"
PORT = 1883
TOPIC = "amplicam/device001/data"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT)

print("Fake sensor started. Sending data every 60 seconds...")

while True:
    # Simulate 20 air quality parameters
    data = {
        "device_id": "device001",
        "pm25": round(random.uniform(0, 150), 2),
        "pm10": round(random.uniform(0, 200), 2),
        "co2": round(random.uniform(400, 2000), 2),
        "co": round(random.uniform(0, 10), 2),
        "no2": round(random.uniform(0, 200), 2),
        "so2": round(random.uniform(0, 100), 2),
        "o3": round(random.uniform(0, 180), 2),
        "temperature": round(random.uniform(-10, 50), 2),
        "humidity": round(random.uniform(0, 100), 2),
        "pressure": round(random.uniform(900, 1100), 2),
        "wind_speed": round(random.uniform(0, 30), 2),
        "wind_direction": round(random.uniform(0, 360), 2),
        "noise": round(random.uniform(30, 120), 2),
        "uv_index": round(random.uniform(0, 11), 2),
        "voc": round(random.uniform(0, 500), 2),
        "aqi": round(random.uniform(0, 500), 2),
        "visibility": round(random.uniform(0, 10), 2),
        "rain": round(random.uniform(0, 50), 2),
        "light": round(random.uniform(0, 1000), 2),
        "battery": round(random.uniform(0, 100), 2),
    }

    message = json.dumps(data)
    client.publish(TOPIC, message)
    print(f"Sent: {message}")
    time.sleep(60)