import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

# Waste percentage
df["Waste_Percentage"] = (
    df["Food_Wasted"] /
    df["Food_Prepared"]
) * 100


# High demand indicator
df["High_Demand"] = (
    df["Guests"] > df["Guests"].mean()
).astype(int)


# Encode pricing levels
pricing_map = {
    "Low":1,
    "Moderate":2,
    "High":3
}

df["Pricing"] = df["Pricing"].map(
    pricing_map
)

df.to_csv(
    "data/processed/features.csv",
    index=False
)

print("Features created")
print(df.head())