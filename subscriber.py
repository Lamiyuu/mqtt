import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "demo/topic"

def on_connect(client, userdata, flags, rc, properties=None):
    print("[SUB] Connected to broker.")
    client.subscribe(TOPIC)
    print(f"[SUB] Subscribed to topic: {TOPIC}")

def on_message(client, userdata, msg):
    print(f"[SUB] Received: {msg.payload.decode('utf-8')}")

client = mqtt.Client(client_id="subscriber", protocol=mqtt.MQTTv5)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()
