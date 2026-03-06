import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("data/student_time_use.csv")

print("Dataset Preview:")
print(data.head())

# Summary statistics
print("\nSummary Statistics:")
print(data.describe())

# Correlation matrix
print("\nCorrelation Matrix:")
print(data.corr())

# -----------------------------
# Correlation Heatmap
# -----------------------------

plt.figure(figsize=(8,6))
sns.heatmap(data.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Between Time Use and Outcomes")
plt.show()

# -----------------------------
# Study Hours vs GPA
# -----------------------------

plt.figure(figsize=(6,4))
sns.scatterplot(x="study_hours", y="gpa", data=data)
plt.title("Study Hours vs GPA")
plt.show()

# -----------------------------
# Sleep vs Stress
# -----------------------------

plt.figure(figsize=(6,4))
sns.scatterplot(x="sleep_hours", y="stress_level", data=data)
plt.title("Sleep Hours vs Stress Level")
plt.show()

# -----------------------------
# Linear Regression Model
# -----------------------------

X = data[["study_hours", "sleep_hours", "social_media_hours", "exercise_hours"]]
y = data["gpa"]

model = LinearRegression()
model.fit(X, y)

print("\nRegression Coefficients:")

for feature, coef in zip(X.columns, model.coef_):
    print(f"{feature}: {coef:.3f}")

print("\nIntercept:", model.intercept_)
