import paho.mqtt.client as mqtt
import random
import time
import math
import csv
import os
from datetime import datetime

# MQTT Broker Configuration
broker = "test.mosquitto.org"
port = 1883

client = mqtt.Client()
client.connect(broker, port)

SAFE_LAT = 12.9716
SAFE_LON = 77.5946

# Long route through Bengaluru
route = [
    (12.9716, 77.5946),
    (12.9730, 77.5960),
    (12.9750, 77.5980),
    (12.9770, 77.6000),
    (12.9790, 77.6030),
    (12.9820, 77.6060),
    (12.9850, 77.6090),
    (12.9880, 77.6120),
    (12.9910, 77.6150),
    (12.9940, 77.6180)
]

index = 0
theft_mode = False

os.makedirs("data", exist_ok=True)
csv_path = "data/vehicle_logs.csv"

if not os.path.exists(csv_path):
    with open(csv_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Latitude",
            "Longitude",
            "Speed",
            "Status",
            "Alert"
        ])

while True:

    # NORMAL MODE
    if not theft_mode:

        lat, lon = route[index]

        speed = random.randint(35, 70)
        status = "Moving"
        alert = "Safe"

        index += 1

        # After completing route, trigger theft mode
        if index >= len(route):
            theft_mode = True

    # THEFT MODE
    else:

        lat = 13.0200 + random.uniform(-0.002, 0.002)
        lon = 77.6600 + random.uniform(-0.002, 0.002)

        speed = random.randint(80, 120)
        status = "Theft Suspected"
        alert = "Vehicle Outside Safe Zone"

    client.publish("vehicle/latitude", round(lat, 6))
    client.publish("vehicle/longitude", round(lon, 6))
    client.publish("vehicle/speed", speed)
    client.publish("vehicle/status", status)
    client.publish("vehicle/alert", alert)

    with open(csv_path, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            round(lat, 6),
            round(lon, 6),
            speed,
            status,
            alert
        ])

    print(
        f"Lat:{lat:.6f} "
        f"Lon:{lon:.6f} "
        f"Speed:{speed} "
        f"Status:{status}"
    )

    time.sleep(3)