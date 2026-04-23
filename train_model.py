import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

# Load data
df = pd.read_csv("data/market_data.csv")

# Encode categorical
le_industry = LabelEncoder()
df["Industry"] = le_industry.fit_transform(df["Industry"])

# Features & target
X = df[[
    "Demand",
    "Growth_Rate",
    "Price",
    "Cost",
    "Marketing_Spend",
    "Conversion_Rate",
    "Economic_Index",
    "Industry"
]]

y = df["Success_Score"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/success_model.pkl")
joblib.dump(le_industry, "models/industry_encoder.pkl")

print("Model trained and saved!")