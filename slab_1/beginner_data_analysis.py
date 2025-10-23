# beginner_data_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Step 1: Load CSV File
# -----------------------------
file_path = input("Enter the CSV file path (e.g., data.csv): ")
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print("File not found. Make sure the path is correct.")
    exit()

print("\n--- First 5 rows of the dataset ---")
print(df.head())

# -----------------------------
# Step 2: Basic Data Info
# -----------------------------
print("\n--- Dataset Info ---")
print(df.info())

numeric_cols = df.select_dtypes(include='number').columns.tolist()
print(f"\nNumeric columns detected: {numeric_cols}")

# Calculate averages
print("\n--- Average of Numeric Columns ---")
for col in numeric_cols:
    avg = df[col].mean()
    print(f"{col}: {avg:.2f}")

# -----------------------------
# Step 3: Bar Chart Example
# -----------------------------
if 'Department' in df.columns and 'Salary' in df.columns:
    dept_salary = df.groupby('Department')['Salary'].mean()
    dept_salary.plot(kind='bar', color='skyblue')
    plt.title('Average Salary by Department')
    plt.xlabel('Department')
    plt.ylabel('Average Salary')
    plt.show()

# -----------------------------
# Step 4: Scatter Plot Example
# -----------------------------
if len(numeric_cols) >= 2:
    x_col = numeric_cols[0]
    y_col = numeric_cols[1]
    plt.scatter(df[x_col], df[y_col], color='green')
    plt.title(f'{x_col} vs {y_col}')
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.show()

# -----------------------------
# Step 5: Heatmap of Correlation
# -----------------------------
if len(numeric_cols) >= 2:
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm')
    plt.title('Correlation Heatmap')
    plt.show()

# -----------------------------
# Step 6: Automatic Insights
# -----------------------------
print("\n--- Insights ---")
if 'Experience' in numeric_cols and 'Salary' in numeric_cols:
    correlation = df['Experience'].corr(df['Salary'])
    print(f"Experience and Salary correlation: {correlation:.2f}")
    if correlation > 0.5:
        print("Insight: More experience tends to result in higher salary.")
    elif correlation < -0.5:
        print("Insight: More experience tends to result in lower salary.")
    else:
        print("Insight: Experience has a weak effect on salary.")
