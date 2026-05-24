import pandas as pd

df = pd.read_csv(
    "data/processed/features.csv"
)

# Estimate predicted waste using waste percentage
df["Predicted_Waste"] = (
    df["Food_Prepared"] *
    df["Waste_Percentage"] / 100
)

df.to_csv(
    "data/processed/final.csv",
    index=False
)

print("Waste estimated")
print(df[[
    "Food_Prepared",
    "Food_Wasted",
    "Predicted_Waste"
]].head())