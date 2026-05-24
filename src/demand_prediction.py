import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load data
df = pd.read_csv(
    "data/processed/features.csv"
)

# Convert categorical columns to numbers
df = pd.get_dummies(
    df,
    columns=[
        "Food_Type",
        "Event_Type",
        "Storage",
        "Purchase_History",
        "Season",
        "Preparation_Method",
        "Location"
    ]
)

# Features
X = df.drop(
    ["Meals_Sold"],
    axis=1
)

# Target
y = df["Meals_Sold"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

# Save model
joblib.dump(
    model,
    "models/demand_model.pkl"
)

print("Model saved successfully")