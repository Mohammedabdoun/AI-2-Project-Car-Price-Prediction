
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# 1. Load cleaned dataset
df = pd.read_csv("cars_cleaned.csv")

print("Dataset loaded successfully!")
print("Number of rows:", len(df))


# 2. Features and target
X = df[
    [
        "year",
        "manufacturer",
        "condition",
        "fuel",
        "odometer",
        "transmission",
        "drive",
        "type",
    ]
]

y = df["price"]


# 3. Define numerical and categorical columns
numeric_features = ["year", "odometer"]

categorical_features = [
    "manufacturer",
    "condition",
    "fuel",
    "transmission",
    "drive",
    "type",
]


# 4. Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", numeric_features),
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features,
        ),
    ]
)


# 5. Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)


# 6. Baseline model
baseline_model = DummyRegressor(strategy="mean")

print("\nTraining Baseline Model...")
baseline_model.fit(X_train, y_train)

baseline_predictions = baseline_model.predict(X_test)


# 7. Random Forest model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "regressor",
            RandomForestRegressor(
                n_estimators=100,
                random_state=42,
                n_jobs=-1,
            ),
        ),
    ]
)

print("\nTraining Random Forest Model...")
model.fit(X_train, y_train)

predictions = model.predict(X_test)


# 8. Evaluation function
def evaluate_model(name, actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    r2 = r2_score(actual, predicted)

    print(f"\n{name} Results:")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 3))


# 9. Evaluate both models
print("\n========== MODEL EVALUATION ==========")

evaluate_model("Baseline Model", y_test, baseline_predictions)

evaluate_model("Random Forest Model", y_test, predictions)


# 10. Save Random Forest model for the Streamlit app
joblib.dump(model, "car_price_model.pkl")

print("\nRandom Forest model saved successfully!")
