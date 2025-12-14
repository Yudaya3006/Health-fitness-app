from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load Models
with open('workout_model.pkl', 'rb') as f:
    model_workout = pickle.load(f)

with open('progress_model.pkl', 'rb') as f:
    model_progress = pickle.load(f)

def calculate_bmi(weight, height):
    return round(weight / ((height/100)**2), 2)

def calculate_calories(age, gender, weight, height, activity):
    if gender == 'Male':
        bmr = 10*weight + 6.25*height - 5*age + 5
    else:
        bmr = 10*weight + 6.25*height - 5*age - 161
    activity_multipliers = {'Low': 1.2, 'Moderate': 1.55, 'High': 1.9}
    return round(bmr * activity_multipliers.get(activity, 1.2))

# --- New Logic: Diet & Water ---
def get_diet_plan(goal, type):
    if goal == 'Lose Weight':
        if type == 'Veg':
            return "Oats, Lentils, Green Salad, Tofu, Brown Rice"
        else:
            return "Boiled Egg, Grilled Chicken, Fish, Salad"
    elif goal == 'Gain Muscle':
        if type == 'Veg':
            return "Paneer, Peanut Butter, Chickpeas, Milk, Nuts"
        else:
            return "Chicken Breast, Eggs, Salmon, Red Meat, Rice"
    else: # Maintain
        return "Balanced Mix: Rice, Dal, Seasonal Veggies, Fruits"

def get_water_intake(weight, activity):
    base = weight * 0.033  # 33ml per kg
    if activity == 'High':
        base += 0.5
    return round(base, 1)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Collect Inputs
        age = int(request.form['age'])
        gender = request.form['gender']
        weight = float(request.form['weight'])
        height = float(request.form['height'])
        activity = request.form['activity']
        goal = request.form['goal']
        sleep = int(request.form['sleep'])
        stress = int(request.form['stress'])
        diet_type = request.form['diet'] # New Input
        
        # Preprocessing
        gender_num = 0 if gender == 'Male' else 1
        activity_num = 0 if activity == 'Low' else 1 if activity == 'Moderate' else 2
        goal_num = 0 if goal == 'Lose Weight' else 1 if goal == 'Maintain' else 2
        
        bmi = calculate_bmi(weight, height)
        calories = calculate_calories(age, gender, weight, height, activity)
        
        # Prediction 1: Workout
        input_data = pd.DataFrame([[age, gender_num, weight, height, bmi, activity_num, goal_num, sleep, stress]],
                                  columns=['Age', 'Gender', 'Weight', 'Height', 'BMI', 'Activity', 'Goal', 'Sleep', 'Stress'])
        workout_prediction = model_workout.predict(input_data)[0]
        
        # Prediction 2: Progress
        progress_input = pd.DataFrame([[weight, goal_num, activity_num]], columns=['Weight', 'Goal', 'Activity'])
        predicted_weight = model_progress.predict(progress_input)[0]
        
        # Logic: Diet & Water
        diet_plan = get_diet_plan(goal, diet_type)
        water_intake = get_water_intake(weight, activity)
        
        return render_template('result.html', 
                               bmi=bmi, 
                               calories=calories, 
                               workout=workout_prediction, 
                               future_weight=round(predicted_weight, 2),
                               diet=diet_plan,
                               water=water_intake)

if __name__ == '__main__':
    app.run(debug=True)