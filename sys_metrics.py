import paho.mqtt.client as mqtt
from datetime import datetime
import os
import time

# Các topic cần theo dõi
TOPICS = [
    "$SYS/broker/uptime",
    "$SYS/broker/clients/connected",
    "$SYS/broker/subscriptions/count",
    "$SYS/broker/load/messages/received/1min",
    "$SYS/broker/load/messages/sent/1min",
]

# Lưu giá trị nhận được từ broker
stats = {topic: "Waiting..." for topic in TOPICS}

def print_stats():
    """In bảng thống kê ra màn hình"""
    now = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    print(f"[{now}] Current Mosquitto Broker Statistics:\n")

    for topic in TOPICS:
        label = topic.replace("$SYS/broker/", "").ljust(35)
        value = stats.get(topic, "Waiting...")
        print(f"{label}: {value}")

def on_connect(client, userdata, flags, rc, properties=None):
    print("[SYS] Connected to broker with result code:", rc)
    for topic in TOPICS:
        client.subscribe(topic)
    print("[SYS] Subscribed to broker topics.")
    print("(Waiting for data...)\n")

def on_message(client, userdata, msg):
    stats[msg.topic] = msg.payload.decode(errors="ignore")
    print_stats()

def main():
    broker_host = "localhost"
    broker_port = 1883

    client = mqtt.Client(client_id="sys_metrics_pretty_py", protocol=mqtt.MQTTv5)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(broker_host, broker_port, 60)

    try:
        client.loop_forever()
    except KeyboardInterrupt:
        print("\n[SYS] Disconnected by user.")
        client.disconnect()

if __name__ == "__main__":
    main()
