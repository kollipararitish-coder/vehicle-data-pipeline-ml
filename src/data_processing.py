import pandas as pd

# Load data
df = pd.read_csv("../data/vehicle_data.csv")

# Clean data
df.dropna(inplace=True)

# Convert timestamp
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Normalize speed
df['speed'] = df['speed'] / df['speed'].max()

print(df.head())