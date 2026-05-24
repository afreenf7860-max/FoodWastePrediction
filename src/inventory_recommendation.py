import pandas as pd

df = pd.read_csv(
    "data/processed/final.csv"
)

# Safety buffer (10%)
buffer = df["Meals_Sold"] * 0.10

# Inventory recommendations
df["Rice_Recommendation"] = (
    (df["Meals_Sold"] + buffer) * 0.12
)

df["Chicken_Recommendation"] = (
    (df["Meals_Sold"] + buffer) * 0.08
)

df["Vegetables_Recommendation"] = (
    (df["Meals_Sold"] + buffer) * 0.06
)

# Round values
df["Rice_Recommendation"] = df[
    "Rice_Recommendation"
].round(2)

df["Chicken_Recommendation"] = df[
    "Chicken_Recommendation"
].round(2)

df["Vegetables_Recommendation"] = df[
    "Vegetables_Recommendation"
].round(2)

df.to_csv(
    "data/processed/output.csv",
    index=False
)

print("Recommendations generated")

print(
    df[[
        "Meals_Sold",
        "Rice_Recommendation",
        "Chicken_Recommendation",
        "Vegetables_Recommendation"
    ]].head()
)