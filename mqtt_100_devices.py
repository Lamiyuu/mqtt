import argparse
import threading
import time
import random
import string
from typing import List
import paho.mqtt.client as mqtt

def rand_id(prefix="dev", n=6):
    return f"{prefix}-" + "".join(random.choices(string.ascii_lowercase + string.digits, k=n))

class SimDevice(threading.Thread):
    def __init__(self, device_id: str, host: str, port: int, interval: float, publish_count: int):
        super().__init__(daemon=True)
        self.device_id = device_id
        self.host = host
        self.port = port
        self.interval = interval
        self.publish_count = publish_count
        self.client = mqtt.Client(client_id=f"{device_id}", protocol=mqtt.MQTTv5)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = lambda c,u,rc,prop=None: print(f"[{self.device_id}] disconnected rc={rc}")

    def on_connect(self, client, userdata, flags, rc, properties=None):
        topic_down = f"devices/{self.device_id}/down"
        client.subscribe(topic_down, qos=1)
        print(f"[{self.device_id}] Connected rc={rc}. Subscribed {topic_down}")

    def on_message(self, client, userdata, msg):
        print(f"[{self.device_id}] < {msg.topic}: {msg.payload.decode(errors='ignore')}")

    def run(self):
        self.client.connect(self.host, self.port, keepalive=60)
        self.client.loop_start()
        topic_up = f"devices/{self.device_id}/up"
        for i in range(self.publish_count):
            payload = {
                "device_id": self.device_id,
                "ts": int(time.time()*1000),
                "seq": i,
                "temp": round(20 + random.random()*5, 2),
                "hum": round(50 + random.random()*10, 2),
            }
            self.client.publish(topic_up, str(payload), qos=1, retain=False)
            print(f"[{self.device_id}] > {topic_up}: {payload}")
            time.sleep(self.interval)
        self.client.loop_stop()
        self.client.disconnect()

def main():
    parser = argparse.ArgumentParser(description="Simulate N MQTT devices publishing and subscribing.")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=1883)
    parser.add_argument("-n", "--num-devices", type=int, default=100)
    parser.add_argument("--interval", type=float, default=1.0, help="Seconds between publishes per device")
    parser.add_argument("--count", type=int, default=5, help="Messages per device")
    args = parser.parse_args()

    devices: List[SimDevice] = []
    for i in range(1, args.num_devices + 1):
        device_id = f"device_{i}"
        dev = SimDevice(device_id, args.host, args.port, args.interval, args.count)
        devices.append(dev)
        dev.start()

    for d in devices:
        d.join()

    print("Simulation complete.")

if __name__ == "__main__":
    main()