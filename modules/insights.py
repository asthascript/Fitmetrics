def generate_insights(df):

    insights = []

    if df["Steps"].mean() < 8000:
        insights.append("Increase your daily walking activity.")

    if df["Sleep_Hours"].mean() < 7:
        insights.append("Try to sleep at least 7-8 hours.")

    if df["Water_Intake_L"].mean() < 3:
        insights.append("Drink more water daily.")

    if (df["Workout"] == "Yes").sum() < len(df) * 0.6:
        insights.append("Exercise more consistently.")

    if len(insights) == 0:
        insights.append("Excellent! Maintain your healthy lifestyle.")

    return insights