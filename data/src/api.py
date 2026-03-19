print("RUNNING...")
print("STARTING SCRIPT")

import pandas as pd
import sqlite3

df = pd.read_csv("../data/vehicle_data.csv")

conn = sqlite3.connect("vehicle.db")

df.to_sql("vehicle_data", conn, if_exists="replace", index=False)

print("Data stored successfully!")