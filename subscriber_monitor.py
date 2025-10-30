import argparse
import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, rc, properties=None):
    print(f"[MON] Connected with result code {rc}")
    client.subscribe(userdata["topic"], qos=1)
    print(f"[MON] Subscribed to {userdata['topic']}")

def on_message(client, userdata, msg):
    print(f"[MON] {msg.topic}: {msg.payload.decode('utf-8', errors='ignore')}")

def main():
    parser = argparse.ArgumentParser(description="Wildcard subscriber to monitor MQTT traffic.")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=1883)
    parser.add_argument("--topic", default="devices/+/up")
    args = parser.parse_args()

    client = mqtt.Client(client_id="monitor", userdata={"topic": args.topic}, protocol=mqtt.MQTTv5)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(args.host, args.port, keepalive=60)
    client.loop_forever()

if __name__ == "__main__":
    main()