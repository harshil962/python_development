# house_price_prediction.py
# Linear Regression Model to Predict House Prices

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# -----------------------------
# Step 1: Load Dataset
# -----------------------------
try:
    df = pd.read_csv('train.csv')  # Make sure train.csv is in the same folder
except FileNotFoundError:
    print("Error: 'train.csv' not found in the current folder.")
    exit()

print("\n--- First 5 rows of the dataset ---")
print(df.head())

# -----------------------------
# Step 2: Select Features & Target
# -----------------------------
features = ['OverallQual', 'GrLivArea', 'GarageCars', 'TotalBsmtSF', 'FullBath', 'YearBuilt']
target = 'SalePrice'

# Select features and target
X = df[features]
y = df[target]

# Fill missing values with median
X = X.fillna(X.median())

# -----------------------------
# Step 3: Split Data
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# -----------------------------
# Step 4: Train Linear Regression Model
# -----------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -----------------------------
# Step 5: Make Predictions
# -----------------------------
y_pred = model.predict(X_test)

# Evaluate Model
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\nModel Evaluation:")
print(f"RMSE: {rmse:.2f}")
print(f"R² Score: {r2:.2f}")

# -----------------------------
# Step 6: Visualize Predictions
# -----------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x=y_test, y=y_pred)
plt.xlabel('Actual Prices')
plt.ylabel('Predicted Prices')
plt.title('Actual vs Predicted House Prices')
plt.show()

# -----------------------------
# Step 7: Predict a New House Price
# -----------------------------
new_house = pd.DataFrame({
    'OverallQual': [7],
    'GrLivArea': [2000],
    'GarageCars': [2],
    'TotalBsmtSF': [800],
    'FullBath': [2],
    'YearBuilt': [2005]
})

predicted_price = model.predict(new_house)
print(f"\nPredicted Price for a New House: ${predicted_price[0]:.2f}")
