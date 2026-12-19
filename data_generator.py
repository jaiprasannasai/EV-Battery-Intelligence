
import pandas as pd
import random
from datetime import datetime, timedelta

print("EV Battery Intelligence - Data Generator")

random.seed(42)

vehicles = [f"EV{i:03d}" for i in range(1, 11)]

records = []
start_time = datetime(2026, 1, 1, 0, 0, 0)

for i in range(1000):

    record = {
        "event_id": i + 1,
        "vehicle_id": random.choice(vehicles),
        "timestamp": start_time + timedelta(minutes=i),
        "temperature": random.randint(25, 55),
        "voltage": random.randint(350, 420),
        "current": random.randint(10, 80),
        "state_of_charge": random.randint(10, 100),
        "state_of_health": random.randint(75, 100),
        "charging_status": random.choice(
            ["Charging", "Discharging", "Idle"]
        ),
        "location": random.choice(
            ["Bengaluru", "Hyderabad", "Chennai", "Mumbai"]
        )
    }

    records.append(record)

df = pd.DataFrame(records)

df.to_csv(
    "data/raw/ev_battery_telemetry.csv",
    index=False
)

print("\nData generation completed!")
print("Total records:", len(df))
print("\nFirst 5 records:")
print(df.head())

print("\nCSV file saved successfully!")
