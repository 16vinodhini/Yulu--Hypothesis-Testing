
import pandas as pd
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "yulu_cleaned.csv"

# Load dataset
df = pd.read_csv(dataset_path)

print("YULU BUSINESS INSIGHTS")

# 1. Overall rental performance
print("\n1. Overall Rental Performance")
print("Total Rentals:", df["count"].sum())
print("Average Hourly Rentals:", round(df["count"].mean(), 2))
print("Maximum Hourly Rentals:", df["count"].max())

# 2. User analysis
print("\n2. User Analysis")
print("Casual Rentals:", df["casual"].sum())
print("Registered Rentals:", df["registered"].sum())

casual_percentage = df["casual"].sum() / df["count"].sum() * 100
registered_percentage = df["registered"].sum() / df["count"].sum() * 100

print("Casual User Percentage:", round(casual_percentage, 2))
print("Registered User Percentage:", round(registered_percentage, 2))

# 3. Peak rental hours
print("\n3. Peak Rental Hours")
hourly = df.groupby("hour")["count"].mean().sort_values(ascending=False)
print(hourly.head(5))

# 4. Seasonal performance
print("\n4. Seasonal Performance")
seasonal = df.groupby("season")["count"].mean().sort_values(ascending=False)
print(seasonal)

# 5. Weather performance
print("\n5. Weather Performance")
weather = df.groupby("weather")["count"].mean().sort_values(ascending=False)
print(weather)

# 6. Working day performance
print("\n6. Working Day Performance")
workingday = df.groupby("workingday")["count"].mean()
print(workingday)

# 7. Monthly rental trends
df["datetime"] = pd.to_datetime(df["datetime"])
df["month"] = df["datetime"].dt.month

print("\n7. Monthly Rental Trends")
monthly = df.groupby("month")["count"].mean().sort_values(ascending=False)
print(monthly)

# 8. Temperature and humidity analysis
print("\n8. Weather Factor Analysis")
print(
    df[["temp", "atemp", "humidity", "windspeed", "count"]]
    .corr()["count"]
    .sort_values(ascending=False)
)

print("\nBusiness Insights Analysis Completed!")

