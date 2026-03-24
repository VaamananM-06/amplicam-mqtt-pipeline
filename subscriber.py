import paho.mqtt.client as mqtt
import json
import psycopg2
from datetime import datetime

BROKER = "localhost"
PORT = 1883
TOPIC = "amplicam/device001/data"

# Connect to database
conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="postgres",
    database="amplicam",
    port=5432
)
cursor = conn.cursor()
print("Connected to database!")

def on_message(client, userdata, message):
    data = json.loads(message.payload.decode())
    print(f"Received and saving: {data['device_id']} at {datetime.now()}")

    cursor.execute("""
        INSERT INTO air_quality (
            device_id, pm25, pm10, co2, co, no2, so2, o3,
            temperature, humidity, pressure, wind_speed, wind_direction,
            noise, uv_index, voc, aqi, visibility, rain, light, battery
        ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        data['device_id'], data['pm25'], data['pm10'], data['co2'],
        data['co'], data['no2'], data['so2'], data['o3'],
        data['temperature'], data['humidity'], data['pressure'],
        data['wind_speed'], data['wind_direction'], data['noise'],
        data['uv_index'], data['voc'], data['aqi'], data['visibility'],
        data['rain'], data['light'], data['battery']
    ))
    conn.commit()
    print("Saved to database!")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect(BROKER, PORT)
client.subscribe(TOPIC)

print("Listening for sensor data...")
client.loop_forever()
