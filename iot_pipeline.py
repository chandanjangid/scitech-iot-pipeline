import json
import random
import time
import paho.mqtt.client as mqtt
from datetime import datetime

# MQTT Configuration
BROKER = "test.mosquitto.org"   # Free public broker (can replace with AWS IoT Core or localhost)
PORT = 1883
TOPIC = "scitech/iot/data"

# Output JSON file
OUTPUT_FILE = "data.json"

# Callback when client connects to broker
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to MQTT Broker!")
        client.subscribe(TOPIC)
    else:
        print(f"❌ Failed to connect, return code {rc}")

# Callback when message is received
def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"📩 Received message: {payload}")

    try:
        data = json.loads(payload)
    except json.JSONDecodeError:
        print("⚠️ Received invalid JSON")
        return

    # Save to local JSON file
    try:
        with open(OUTPUT_FILE, "r") as f:
            existing_data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        existing_data = []

    existing_data.append(data)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(existing_data, f, indent=4)

    print(f"💾 Data saved to {OUTPUT_FILE}")


# Function to simulate sensor data
def generate_sensor_data():
    temperature = round(random.uniform(20.0, 35.0), 2)   # Celsius
    energy_usage = round(random.uniform(100.0, 500.0), 2) # Watts
    timestamp = datetime.now().isoformat()

    return {
        "timestamp": timestamp,
        "temperature": temperature,
        "energy_usage": energy_usage
    }

def main():
    # Setup MQTT client
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    print("🔌 Connecting to broker...")
    client.connect(BROKER, PORT, 60)

    # Start loop in background thread
    client.loop_start()

    try:
        while True:
            sensor_data = generate_sensor_data()
            payload = json.dumps(sensor_data)

            # Publish sensor data
            client.publish(TOPIC, payload)
            print(f"📤 Published: {payload}")

            time.sleep(5)  # Delay between readings

    except KeyboardInterrupt:
        print("\n🛑 Stopping IoT pipeline...")
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
