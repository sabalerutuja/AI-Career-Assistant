import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# Sample Training Data
data = {
    "cgpa": [9.2, 8.8, 7.5, 6.8, 8.0, 7.2, 9.5, 6.5, 8.6, 7.8],
    "projects": [5, 4, 3, 2, 4, 3, 6, 1, 5, 3],
    "internships": [2, 2, 1, 0, 1, 1, 3, 0, 2, 1],
    "communication": [9, 8, 7, 5, 8, 6, 10, 5, 9, 7],
    "aptitude": [90, 85, 75, 60, 80, 70, 95, 55, 88, 78],
    "placed": [1, 1, 1, 0, 1, 0, 1, 0, 1, 1]
}

# Create DataFrame
df = pd.DataFrame(data)

# Features and Target
X = df[["cgpa", "projects", "internships", "communication", "aptitude"]]
y = df["placed"]

# Train Model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save Model
joblib.dump(model, "models/placement_model.pkl")

print("✅ Placement Model Trained Successfully!")