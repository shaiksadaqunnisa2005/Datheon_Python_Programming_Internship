
# Datheon Python Programming Internship
# Task 2: Housing Price Prediction

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.pipeline import Pipeline

print("=" * 55)
print("       HOUSING PRICE PREDICTION SYSTEM")
print("=" * 55)

# Step 1: Load the dataset
print("\nLoading California Housing Dataset...")

housing = fetch_california_housing(as_frame=True)
data = housing.frame

print("\nDataset loaded successfully!")
print("Dataset shape:", data.shape)

# Step 2: Display dataset information
print("\nFirst five records:")
print(data.head())

print("\nDataset information:")
print(data.info())

print("\nMissing values:")
print(data.isnull().sum())

# Step 3: Separate features and target
X = data.drop("MedHouseVal", axis=1)
y = data["MedHouseVal"]

# Step 4: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Step 5: Create machine learning models
models = {
    "Linear Regression": LinearRegression(),
    "Ridge Regression": Ridge(alpha=1.0),
    "Lasso Regression": Lasso(alpha=0.001, max_iter=10000)
}

results = []

print("\nTraining and evaluating models...")

# Step 6: Train and evaluate each model
for name, model in models.items():

    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    results.append({
        "Model": name,
        "RMSE": rmse,
        "MAE": mae,
        "R2 Score": r2
    })

    print("\nModel:", name)
    print("RMSE:", round(rmse, 4))
    print("MAE:", round(mae, 4))
    print("R2 Score:", round(r2, 4))

# Step 7: Compare model results
results_df = pd.DataFrame(results)

print("\n" + "=" * 55)
print("             MODEL COMPARISON")
print("=" * 55)

print(results_df.to_string(index=False))

# Step 8: Identify the best model
best_model = results_df.loc[results_df["RMSE"].idxmin()]

print("\nBest Model:", best_model["Model"])
print("Lowest RMSE:", round(best_model["RMSE"], 4))

# Step 9: Visualize model performance
plt.figure(figsize=(9, 5))

plt.bar(results_df["Model"], results_df["RMSE"])

plt.title("Housing Price Prediction - RMSE Comparison")
plt.xlabel("Machine Learning Models")
plt.ylabel("RMSE")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("model_comparison.png")
plt.show()

print("\nGraph saved as model_comparison.png")

print("\nHousing Price Prediction completed successfully!")
