import time, json, random, subprocess
BROKER_IP = "192.168.1.10"
MQTT_TOPIC = "voltcycle/sorting/vibration/01"

def simulate_vibration(seq):
    # Warning: Baseline + 0.7, Alarm: >= 4.5
    baseline = 1.0
    val = random.choices(
        [round(random.uniform(0.5, 1.5), 1), round(random.uniform(baseline+0.7, 3.5), 1), round(random.uniform(4.5, 8.0), 1)], 
        weights=[0.9, 0.08, 0.02])[0]
    return {
        "sensor_id": "vibration_01",
        "sequence_number": seq,
        "value": val,
        "unit": "mm/s RMS"
    }

seq = 0
while True:
    seq += 1
    payload_str = json.dumps(simulate_vibration(seq))
    subprocess.run(["mosquitto_pub", "-h", BROKER_IP, "-t", MQTT_TOPIC, "-m", payload_str], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Sent: {payload_str}")
    time.sleep(10) # frequent