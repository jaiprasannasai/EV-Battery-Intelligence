

import pandas as pd

print("EV BATTERY DATA CLEANING STARTED")

# 1. Read raw data
df = pd.read_csv("data/raw/ev_battery_telemetry.csv")

print("Original records:", len(df))

# 2. Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(
    df["timestamp"], errors="coerce"
)

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Remove duplicate event IDs
df = df.drop_duplicates(subset=["event_id"])

# 5. Define valid data conditions
valid = (
    df["timestamp"].notna()
    & df["vehicle_id"].notna()
    & df["temperature"].between(-20, 80)
    & df["voltage"].between(0, 500)
    & df["current"].between(0, 200)
    & df["state_of_charge"].between(0, 100)
    & df["state_of_health"].between(0, 100)
    & df["charging_status"].isin(
        ["Charging", "Discharging", "Idle"]
    )
)

# 6. Separate valid and invalid records
clean_df = df[valid].copy()
rejected_df = df[~valid].copy()

# 7. Add battery temperature alert
clean_df["temperature_alert"] = (
    clean_df["temperature"] > 45
)

# 8. Save cleaned data
clean_df.to_csv(
    "data/processed/cleaned_ev_battery.csv",
    index=False
)

# 9. Save rejected data
rejected_df.to_csv(
    "data/rejected/rejected_ev_battery.csv",
    index=False
)

# 10. Display results
print("\nDATA CLEANING COMPLETED")
print("Original records:", len(df))
print("Clean records:", len(clean_df))
print("Rejected records:", len(rejected_df))
print(
    "High temperature records:",
    clean_df["temperature_alert"].sum()
)
print("\nCleaned data saved successfully!")
