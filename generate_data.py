import pandas as pd
import random

data = []
for _ in range(1000):
    age = random.randint(18, 60)
    gender = random.choice([0, 1]) # 0: Male, 1: Female
    weight = random.randint(45, 120)
    height = random.randint(150, 200)
    bmi = weight / ((height/100)**2)
    activity = random.choice([0, 1, 2]) # 0: Low, 1: Mod, 2: High
    goal = random.choice([0, 1, 2]) # 0: Lose, 1: Maintain, 2: Gain
    sleep = random.randint(4, 10)   # Hours of sleep
    stress = random.randint(1, 10)  # Stress level 1-10
    
    # 1. Workout Logic (Classification)
    if stress > 7:
        workout = "Yoga"
    elif bmi > 28 or goal == 0:
        workout = "Cardio"
    elif goal == 2 and sleep > 6:
        workout = "Strength"
    elif activity == 2 and sleep > 6:
        workout = "HIIT"
    else:
        workout = "Mixed"
    
    # 2. Future Weight Logic (Linear Regression Target)
    # If goal is lose (0), weight drops. If gain (2), weight increases.
    if goal == 0:
        future_weight = weight - random.uniform(0.3, 0.7)
    elif goal == 2:
        future_weight = weight + random.uniform(0.2, 0.5)
    else:
        future_weight = weight + random.uniform(-0.1, 0.1)

    data.append([age, gender, weight, height, bmi, activity, goal, sleep, stress, workout, future_weight])

df = pd.DataFrame(data, columns=['Age', 'Gender', 'Weight', 'Height', 'BMI', 'Activity', 'Goal', 'Sleep', 'Stress', 'Workout', 'FutureWeight'])
df.to_csv('fitness_data.csv', index=False)
print("Data with Sleep, Stress & Future Weight generated.")