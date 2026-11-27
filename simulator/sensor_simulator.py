
import random
import time
import csv
from pathlib import Path
from datetime import datetime

# Project data file location
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

CSV_FILE = DATA_DIR / "sensor_readings.csv"

# Sample sensor locations in Pune
sensors = [
    {"sensor_id": "PUNE_001", "area": "Shivajinagar"},
    {"sensor_id": "PUNE_002", "area": "Kothrud"},
    {"sensor_id": "PUNE_003", "area": "Hadapsar"},
    {"sensor_id": "PUNE_004", "area": "Hinjewadi"},
    {"sensor_id": "PUNE_005", "area": "Swargate"}
]

def generate_reading(sensor):
    return {
        "sensor_id": sensor["sensor_id"],
        "area": sensor["area"],
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "pm25": round(random.uniform(10, 150), 2),
        "pm10": round(random.uniform(20, 200), 2),
        "co": round(random.uniform(0.1, 5.0), 2),
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(30, 90), 2)
    }

def save_reading(reading):
    file_exists = CSV_FILE.exists()

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=reading.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(reading)

if __name__ == "__main__":
    print("Starting Pune Air Quality Sensor Simulator...")
    print(f"Saving readings to: {CSV_FILE}")
    print("Press Ctrl + C to stop.\n")

    try:
        while True:
            sensor = random.choice(sensors)
            reading = generate_reading(sensor)

            save_reading(reading)

            print(
                f"{reading['sensor_id']} | "
                f"{reading['area']} | "
                f"PM2.5: {reading['pm25']} | "
                f"PM10: {reading['pm10']}"
            )

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nSimulator stopped.")
