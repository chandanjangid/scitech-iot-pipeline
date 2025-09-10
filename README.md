IoT Data Pipeline – Scitech Industries Assignment
 Author
Chandan jangir

 Objective

This project simulates a simple IoT data pipeline similar to how Scitech Edge Devices handle real-time data.

The pipeline:

Simulates sensor readings (temperature & energy usage).

Publishes data to an MQTT broker.

Subscribes to the same topic to receive data.

Stores received data into a local JSON file (data.json).

📂 Project Structure
scitech_iot_assignment/
│── iot_pipeline.py       # Main script
│── requirements.txt      # Required Python libraries
│── data.json             # Output file (auto-created)
│── README.md             # Instructions for submission

⚙️ Requirements

Python 3.8+

Libraries:

paho-mqtt

Install dependencies
Run this inside the project folder:
pip install -r requirements.txt


requirements.txt contains:
paho-mqtt

 How to Run

Navigate to the project folder:
cd scitech_iot_assignment

Run the main script:
python iot_pipeline.py


The script will:

Generate simulated temperature & energy readings.
Publish & subscribe to the MQTT broker (test.mosquitto.org).
Save received data into data.json.

Sample Output
Console (publisher & subscriber):
Published: {"timestamp": "2025-09-10T14:07:01.745836", "temperature": 27.29, "energy_usage": 283.08}
Received message: {"timestamp": "2025-09-10T14:07:01.745836", "temperature": 27.29, "energy_usage": 283.08}


data.json (after a few runs):
 
    {
        "timestamp": "2025-09-10T14:06:31.739358",
        "temperature": 32.78,
        "energy_usage": 135.11
    },
    {
        "timestamp": "2025-09-10T14:06:36.740399",
        "temperature": 31.51,
        "energy_usage": 291.93
    },


Assumptions

Used simulated data because actual Raspberry Pi + DHT11/DHT22 sensor hardware is not available.

The code is modular: generate_sensor_data() can easily be swapped with GPIO sensor reads if hardware is provided.

Public MQTT broker (test.mosquitto.org) is used for testing. This can be replaced with a local Mosquitto or AWS IoT Core broker by updating broker settings in the code.