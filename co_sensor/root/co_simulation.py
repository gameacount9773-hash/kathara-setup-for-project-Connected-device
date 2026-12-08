import json
import random
import subprocess
import time

BROKER_IP = "192.168.1.10"
MQTT_TOPIC = "voltcycle/safety/gas/01"  # CO

def simulate_co(seq):
    val = random.choices(
        [
            round(random.uniform(0, 10), 1),
            round(random.uniform(35, 100), 1),
            round(random.uniform(200, 300), 1),
        ],
        weights=[0.9, 0.08, 0.02],
    )[0]
    return {
        "sensor_id": "co_01",
        "sequence_number": seq,  # 必須加這行才會送出去
        "value": val,
        "unit": "ppm",
    }

seq = 0
while True:
    seq += 1
    payload_str = json.dumps(simulate_co(seq))  # 記得把 seq 傳進去
    subprocess.run(
        ["mosquitto_pub", "-h", BROKER_IP, "-t", MQTT_TOPIC, "-q", "1", "-m", payload_str],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Sent: {payload_str}")
    time.sleep(1)