import json
import random
import subprocess
import time

BROKER_IP = "192.168.1.10"
MQTT_TOPIC = "voltcycle/safety/smoke/01"


def simulate_smoke(seq):
    # 正常 0, 觸發為 1
    val = random.choices([0, 1], weights=[0.98, 0.02])[0]
    return {
        "sensor_id": "smoke_01",
        "sequence_number": seq,
        "value": val,
        "unit": "state",
    }


seq = 0
while True:
    seq += 1
    payload_str = json.dumps(simulate_smoke(seq))
    subprocess.run(
        ["mosquitto_pub", "-h", BROKER_IP, "-t", MQTT_TOPIC, "-q", "2", "-m", payload_str],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Sent: {payload_str}")
    time.sleep(10)  # 頻率：Heartbeat 10秒