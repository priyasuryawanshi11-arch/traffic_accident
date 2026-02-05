# analysis.py

import pandas as pd
import os

# File paths
data_folder = "data"
input_file = os.path.join(data_folder, "accidents.csv")
output_file = os.path.join(data_folder, "accidents_cleaned.csv")

# Step 1: Read original CSV
df = pd.read_csv(input_file)

# Step 2: Clean data
# Drop rows with missing Latitude or Longitude
df = df.dropna(subset=["Latitude", "Longitude", "Date", "Time"])

# Step 3: Add 'Hour' column from Time
df["Hour"] = pd.to_datetime(df["Time"], errors='coerce').dt.hour

# Step 4: Keep only relevant columns
columns_to_keep = ["Date", "Time", "Hour", "Latitude", "Longitude",
                   "Road_Surface_Conditions", "Weather_Conditions", "Accident_Severity"]
df = df[columns_to_keep]

# Step 5: Save cleaned CSV
df.to_csv(output_file, index=False)

print(f"Cleaned data saved as {output_file}")
