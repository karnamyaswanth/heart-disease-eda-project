import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folders
os.makedirs("charts", exist_ok=True)
os.makedirs("report", exist_ok=True)

# Column names
columns = [
    "age","sex","cp","trestbps","chol",
    "fbs","restecg","thalach","exang",
    "oldpeak","slope","ca","thal","target"
]

# Load data
df = pd.read_csv("data/heart.csv", names=columns)

# Handle missing values
df.replace("?", np.nan, inplace=True)
df = df.apply(pd.to_numeric, errors="coerce")
df.fillna(df.median(numeric_only=True), inplace=True)

print("Dataset Shape:", df.shape)

# Statistical Summary
summary = df.describe()

with open("report/statistical_summary.txt", "w") as f:
    f.write(summary.to_string())

# Chart 1 - Age Distribution
plt.figure(figsize=(8,5))
sns.histplot(df["age"], bins=20, kde=True)
plt.title("Age Distribution")
plt.savefig("charts/chart1_age_distribution.png")
plt.close()

# Chart 2 - Heart Disease Distribution
plt.figure(figsize=(8,5))
sns.countplot(x="target", data=df)
plt.title("Heart Disease Distribution")
plt.savefig("charts/chart2_target_distribution.png")
plt.close()

# Chart 3 - Cholesterol Boxplot
plt.figure(figsize=(8,5))
sns.boxplot(x=df["chol"])
plt.title("Cholesterol Distribution")
plt.savefig("charts/chart3_cholesterol_boxplot.png")
plt.close()

# Chart 4 - Correlation Heatmap
plt.figure(figsize=(12,8))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("charts/chart4_heatmap.png")
plt.close()

# Chart 5 - Age vs Cholesterol
plt.figure(figsize=(8,5))
sns.scatterplot(x="age", y="chol", hue="target", data=df)
plt.title("Age vs Cholesterol")
plt.savefig("charts/chart5_scatter.png")
plt.close()

# Findings Report
report = """
EXPLORATORY DATA ANALYSIS REPORT

Dataset:
Heart Disease Dataset

Key Findings:
1. Most patients are middle-aged and older adults.
2. Heart disease cases are well represented in the dataset.
3. Cholesterol levels vary significantly among patients.
4. Correlation heatmap identifies important relationships between variables.
5. Age and cholesterol show visible patterns across disease categories.

Conclusion:
EDA helped identify trends, distributions, and relationships
between important health attributes related to heart disease.
"""

with open("report/findings.txt", "w") as f:
    f.write(report)

print("EDA Project Completed Successfully!")