def calculate_health_score(df):

    avg_steps = df["Steps"].mean()
    avg_sleep = df["Sleep_Hours"].mean()
    avg_water = df["Water_Intake_L"].mean()
    workout_days = (df["Workout"] == "Yes").sum()

    score = 0

    # Steps
    if avg_steps >= 10000:
        score += 30
    elif avg_steps >= 8000:
        score += 25
    elif avg_steps >= 5000:
        score += 15
    else:
        score += 5

    # Sleep
    if avg_sleep >= 8:
        score += 30
    elif avg_sleep >= 7:
        score += 25
    elif avg_sleep >= 6:
        score += 15
    else:
        score += 5

    # Water
    if avg_water >= 4:
        score += 20
    elif avg_water >= 3:
        score += 15
    elif avg_water >= 2:
        score += 10
    else:
        score += 5

    # Workout
    total_days = len(df)
    percentage = (workout_days / total_days) * 100

    if percentage >= 80:
        score += 20
    elif percentage >= 50:
        score += 15
    else:
        score += 5

    if score >= 80:
        risk = "LOW"
    elif score >= 60:
        risk = "MODERATE"
    else:
        risk = "HIGH"

    return score, risk