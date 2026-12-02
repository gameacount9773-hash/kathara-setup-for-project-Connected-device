import time, json, random, subprocess
BROKER_IP = "192.168.1.10"
MQTT_TOPIC = "voltcycle/sorting/voltage/01"

def simulate_voltage(seq):
    # simulate outlet voltage，Alarm > 2.0V
    val = random.choices(
        [round(random.uniform(1.0, 1.9), 2), round(random.uniform(2.1, 4.2), 2)], 
        weights=[0.95, 0.05])[0]
    return {
        "sensor_id": "voltage_01",
        "sequence_number": seq,
        "value": val,
        "unit": "V per cell"
    }

seq = 0
while True:
    seq += 1
    payload_str = json.dumps(simulate_voltage(seq))
    subprocess.run(["mosquitto_pub", "-h", BROKER_IP, "-t", MQTT_TOPIC, "-m", payload_str], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Sent: {payload_str}")
    time.sleep(1) # frequentie 2s