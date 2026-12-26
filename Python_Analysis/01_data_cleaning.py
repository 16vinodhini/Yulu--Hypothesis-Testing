
import pandas as pd
from pathlib import Path

# Set project paths
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "yulu_data.csv"

# Load dataset
df = pd.read_csv(dataset_path)

print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Convert datetime column
df["datetime"] = pd.to_datetime(df["datetime"])

# Extract date and time features
df["date"] = df["datetime"].dt.date
df["hour"] = df["datetime"].dt.hour
df["day"] = df["datetime"].dt.day
df["month"] = df["datetime"].dt.month
df["year"] = df["datetime"].dt.year
df["weekday"] = df["datetime"].dt.day_name()

# Check rental totals
print("\nTotal Rentals:", df["count"].sum())
print("Registered Rentals:", df["registered"].sum())
print("Casual Rentals:", df["casual"].sum())

# Save cleaned dataset
cleaned_path = project_folder / "Dataset" / "yulu_cleaned.csv"
df.to_csv(cleaned_path, index=False)

print("\nData cleaning completed successfully!")
print("Cleaned dataset saved:", cleaned_path)

