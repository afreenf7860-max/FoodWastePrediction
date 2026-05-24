import pandas as pd

df = pd.read_csv(
    "data/raw/restaurant_data.csv"
)

# Remove duplicates
df.drop_duplicates(
    inplace=True
)

# Fill missing values
df.fillna(
    0,
    inplace=True
)

# Rename columns to easier names
df.rename(
    columns={
        "Type of Food":"Food_Type",
        "Number of Guests":"Guests",
        "Event Type":"Event_Type",
        "Quantity of Food":"Food_Prepared",
        "Storage Conditions":"Storage",
        "Purchase History":"Purchase_History",
        "Seasonality":"Season",
        "Preparation Method":"Preparation_Method",
        "Geographical Location":"Location",
        "Pricing":"Pricing",
        "Wastage Food Amount":"Food_Wasted"
    },
    inplace=True
)

# Create an estimated Meals_Sold column
df["Meals_Sold"] = (
    df["Food_Prepared"] - df["Food_Wasted"]
)

df.to_csv(
    "data/processed/cleaned_data.csv",
    index=False
)

print("Cleaning completed")
print(df.head())