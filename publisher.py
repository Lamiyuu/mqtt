import paho.mqtt.client as mqtt
import time
import json

BROKER = "localhost"
PORT = 1883
TOPIC = "demo/topic"

client = mqtt.Client(client_id="publisher", protocol=mqtt.MQTTv5)

client.connect(BROKER, PORT, 60)
client.loop_start()

print("[PUB] Connected to broker, start publishing...")

for i in range(1, 11):
    data = {
        "id": i,
        "temperature": round(20 + i * 0.3, 2),
        "humidity": round(50 + i * 0.5, 2),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    client.publish(TOPIC, json.dumps(data), qos=1)
    print(f"[PUB] Sent message {i}: {data}")
    time.sleep(1)

client.loop_stop()
client.disconnect()
print("[PUB] Finished publishing.")
