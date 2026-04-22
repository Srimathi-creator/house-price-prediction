# ================================
# HOUSE PRICE PREDICTION PROJECT
# ================================

# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Step 2: Load Dataset
data = fetch_california_housing()

# Convert to DataFrame
df = pd.DataFrame(data.data, columns=data.feature_names)
df['PRICE'] = data.target

print("Dataset Preview:")
print(df.head())

# Step 3: Check Data Info
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# Step 4: Define Features and Target
X = df.drop("PRICE", axis=1)
y = df["PRICE"]

# Step 5: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ================================
# MODEL 1: Linear Regression
# ================================
print("\n----- Linear Regression -----")

lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

y_pred_lr = lr_model.predict(X_test)

# Evaluation
mae_lr = mean_absolute_error(y_test, y_pred_lr)
mse_lr = mean_squared_error(y_test, y_pred_lr)
r2_lr = r2_score(y_test, y_pred_lr)

print("MAE:", mae_lr)
print("MSE:", mse_lr)
print("R2 Score:", r2_lr)

# ================================
# MODEL 2: Decision Tree
# ================================
print("\n----- Decision Tree -----")

dt_model = DecisionTreeRegressor(random_state=42)
dt_model.fit(X_train, y_train)

y_pred_dt = dt_model.predict(X_test)

# Evaluation
mae_dt = mean_absolute_error(y_test, y_pred_dt)
mse_dt = mean_squared_error(y_test, y_pred_dt)
r2_dt = r2_score(y_test, y_pred_dt)

print("MAE:", mae_dt)
print("MSE:", mse_dt)
print("R2 Score:", r2_dt)

# ================================
# COMPARISON
# ================================
print("\n===== MODEL COMPARISON =====")

comparison = pd.DataFrame({
    "Model": ["Linear Regression", "Decision Tree"],
    "MAE": [mae_lr, mae_dt],
    "MSE": [mse_lr, mse_dt],
    "R2 Score": [r2_lr, r2_dt]
})

print(comparison)

# ================================
# BEST MODEL
# ================================
best_model = comparison.loc[comparison["R2 Score"].idxmax()]

print("\nBest Model Based on R2 Score:")
print(best_model)


plt.figure()
plt.scatter(y_test, y_pred_lr)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Linear Regression: Actual vs Predicted")
plt.show()