
import pandas as pd
from pathlib import Path
from scipy.stats import f_oneway, chi2_contingency

# Project paths
project_folder = Path(__file__).resolve().parent.parent
dataset_path = project_folder / "Dataset" / "yulu_cleaned.csv"

# Load dataset
df = pd.read_csv(dataset_path)

print("STATISTICAL ANALYSIS")

# 1. ANOVA: Rentals across seasons
season_groups = [
    group["count"].values
    for _, group in df.groupby("season")
]

season_f, season_p = f_oneway(*season_groups)

print("\n1. ANOVA - Seasonal Rental Differences")
print("F-statistic:", round(season_f, 4))
print("P-value:", season_p)

if season_p < 0.05:
    print("Result: Average rentals differ significantly across seasons.")
else:
    print("Result: No statistically significant seasonal difference found.")

# 2. ANOVA: Rentals across weather conditions
weather_groups = [
    group["count"].values
    for _, group in df.groupby("weather")
]

weather_f, weather_p = f_oneway(*weather_groups)

print("\n2. ANOVA - Weather Rental Differences")
print("F-statistic:", round(weather_f, 4))
print("P-value:", weather_p)

if weather_p < 0.05:
    print("Result: Average rentals differ significantly across weather conditions.")
else:
    print("Result: No statistically significant weather difference found.")

# 3. Chi-Square: Working day and demand category
median_rentals = df["count"].median()

df["demand_category"] = (
    df["count"] > median_rentals
).map({True: "High", False: "Low"})

workingday_table = pd.crosstab(
    df["workingday"],
    df["demand_category"]
)

chi2, p_value, dof, expected = chi2_contingency(workingday_table)

print("\n3. Chi-Square - Working Day and Demand")
print(workingday_table)
print("Chi-Square Statistic:", round(chi2, 4))
print("P-value:", p_value)
print("Degrees of Freedom:", dof)

if p_value < 0.05:
    print("Result: Working-day status and demand category are associated.")
else:
    print("Result: No statistically significant association found.")

# 4. Chi-Square: Season and demand category
season_table = pd.crosstab(
    df["season"],
    df["demand_category"]
)

chi2_season, p_season, dof_season, expected_season = chi2_contingency(
    season_table
)

print("\n4. Chi-Square - Season and Demand")
print(season_table)
print("Chi-Square Statistic:", round(chi2_season, 4))
print("P-value:", p_season)

if p_season < 0.05:
    print("Result: Season and demand category are associated.")
else:
    print("Result: No statistically significant association found.")

print("\nStatistical Analysis Completed!")

