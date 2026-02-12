import pandas as pd

crime_data_from_csv = pd.read_csv("crime.csv")

crime_data_from_csv["risk"] = crime_data_from_csv["ViolentCrimesPerPop"].apply(
    lambda x: "High-Crime" if x >= 0.50 else "Low-Crime")

crime_groupsbyRisk = crime_data_from_csv.groupby("risk")

average_unemployment = crime_groupsbyRisk["PctUnemployed"].mean()

print("Average Unemployment Rate by Crime Risk Level:\n")

for risk_level, avg_value in average_unemployment.items():
    print(f"{risk_level}: {avg_value:.4f}")