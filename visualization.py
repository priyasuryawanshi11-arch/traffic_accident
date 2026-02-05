# visualization.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set Seaborn style
sns.set(style="whitegrid")

# Load cleaned accident data
data_file = os.path.join("data", "accidents_cleaned.csv")
df = pd.read_csv(data_file)

print("Data sample:")
print(df.head())

# 1️⃣ Accident Severity Count
plt.figure(figsize=(8,5))
sns.countplot(x="Accident_Severity", data=df)
plt.title("Accident Severity Count")
plt.xlabel("Severity")
plt.ylabel("Count")
plt.savefig("accident_severity_count.png")
plt.show()   # <-- screen pe dikhega

# 2️⃣ Weather vs Accident Severity
plt.figure(figsize=(12,6))
sns.countplot(x="Weather_Conditions", hue="Accident_Severity", data=df)
plt.title("Weather Conditions vs Accident Severity")
plt.xlabel("Weather Conditions")
plt.ylabel("Count")
plt.xticks(rotation=45, ha='right')
plt.legend(title="Severity")
plt.tight_layout()
plt.savefig("weather_vs_severity.png")
plt.show()

# 3️⃣ Hourly Accident Distribution
plt.figure(figsize=(10,5))
sns.histplot(df["Hour"], bins=24, kde=False)
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.xticks(range(0,25))
plt.savefig("hourly_accidents.png")
plt.show()

print("✅ Visualization completed successfully!")
