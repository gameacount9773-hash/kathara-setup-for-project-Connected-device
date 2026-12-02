import json
import random
import subprocess
import time

BROKER_IP = "192.168.1.10"
MQTT_TOPIC = "voltcycle/safety/gas/02"


def simulate_h2(seq):
    # Simulated Hydrogen Concentration (% LEL): 90% (normal range), 10% (occasionally abnormally high—for alarm testing purposes)
    val = random.choices(
        [
            round(random.uniform(0.0, 1.5), 2),
            round(random.uniform(4.5, 10.0), 2),
        ],
        weights=[0.9, 0.1],
    )[0]
    return {
        "sensor_id": "h2_01",
        "sequence_number": seq,
        "value": val,
        "unit": "% LEL",
    }


seq = 0
while True:
    seq += 1
    payload_str = json.dumps(simulate_h2(seq))
    subprocess.run(
        ["mosquitto_pub", "-h", BROKER_IP, "-t", MQTT_TOPIC, "-q", "1", "-m", payload_str],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Sent: {payload_str}")
    time.sleep(2)