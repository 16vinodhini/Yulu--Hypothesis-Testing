
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "yulu_cleaned.csv"
visualization_folder = project_folder / "Visualizations"
visualization_folder.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(dataset_path)

# Convert datetime
df["datetime"] = pd.to_datetime(df["datetime"])

# 1. Rental Distribution
print("Rental Summary:")
print(df["count"].describe())

plt.figure(figsize=(8, 5))
sns.histplot(df["count"], bins=40, kde=True)
plt.title("Distribution of Bike Rentals")
plt.xlabel("Number of Rentals")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(visualization_folder / "rental_distribution.png", dpi=300)
plt.show()

# 2. Hourly Rental Trends
hourly_rentals = df.groupby("hour")["count"].mean()

print("\nAverage Hourly Rentals:")
print(hourly_rentals)

plt.figure(figsize=(10, 5))
sns.lineplot(x=hourly_rentals.index, y=hourly_rentals.values, marker="o")
plt.title("Average Bike Rentals by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Rentals")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()
plt.savefig(visualization_folder / "hourly_rental_trends.png", dpi=300)
plt.show()

# 3. Seasonal Rental Analysis
season_rentals = df.groupby("season")["count"].mean()

print("\nAverage Rentals by Season:")
print(season_rentals)

plt.figure(figsize=(8, 5))
sns.barplot(x=season_rentals.index, y=season_rentals.values)
plt.title("Average Bike Rentals by Season")
plt.xlabel("Season")
plt.ylabel("Average Rentals")
plt.tight_layout()
plt.savefig(visualization_folder / "seasonal_rentals.png", dpi=300)
plt.show()

# 4. Weather Analysis
weather_rentals = df.groupby("weather")["count"].mean()

print("\nAverage Rentals by Weather:")
print(weather_rentals)

plt.figure(figsize=(8, 5))
sns.barplot(x=weather_rentals.index, y=weather_rentals.values)
plt.title("Average Bike Rentals by Weather")
plt.xlabel("Weather Condition")
plt.ylabel("Average Rentals")
plt.tight_layout()
plt.savefig(visualization_folder / "weather_rentals.png", dpi=300)
plt.show()

# 5. Working Day Analysis
workingday_rentals = df.groupby("workingday")["count"].mean()

print("\nAverage Rentals on Working and Non-Working Days:")
print(workingday_rentals)

plt.figure(figsize=(7, 5))
sns.barplot(x=workingday_rentals.index, y=workingday_rentals.values)
plt.title("Bike Rentals: Working Day vs Non-Working Day")
plt.xlabel("Working Day (0 = No, 1 = Yes)")
plt.ylabel("Average Rentals")
plt.tight_layout()
plt.savefig(visualization_folder / "workingday_rentals.png", dpi=300)
plt.show()

# 6. Casual vs Registered Users
user_totals = df[["casual", "registered"]].sum()

print("\nUser Type Totals:")
print(user_totals)

plt.figure(figsize=(7, 5))
plt.pie(
    user_totals,
    labels=user_totals.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Casual vs Registered Rentals")
plt.tight_layout()
plt.savefig(visualization_folder / "user_type_distribution.png", dpi=300)
plt.show()

print("\nExploratory Data Analysis Completed!")

