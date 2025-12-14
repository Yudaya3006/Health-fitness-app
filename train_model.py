import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression
import pickle

# Load data
df = pd.read_csv("fitness_data.csv")

# --- Model 1: Workout Recommendation (Classification) ---
X_class = df[['Age', 'Gender', 'Weight', 'Height', 'BMI', 'Activity', 'Goal', 'Sleep', 'Stress']]
y_class = df['Workout']

model_workout = RandomForestClassifier()
model_workout.fit(X_class, y_class)

# --- Model 2: Progress Prediction (Linear Regression) ---
# Predict next week's weight based on current weight and goal
X_reg = df[['Weight', 'Goal', 'Activity']]
y_reg = df['FutureWeight']

model_progress = LinearRegression()
model_progress.fit(X_reg, y_reg)

# Save both models
with open('workout_model.pkl', 'wb') as f:
    pickle.dump(model_workout, f)

with open('progress_model.pkl', 'wb') as f:
    pickle.dump(model_progress, f)

print("✅ Both models trained and saved!")