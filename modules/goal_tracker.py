def calculate_goal_achievement(df):
    """
    Calculates the percentage of days the user
    achieved the daily step goal.
    """

    GOAL_STEPS = 10000

    goal_days = (df["Steps"] >= GOAL_STEPS).sum()

    total_days = len(df)

    success_rate = round((goal_days / total_days) * 100, 2)

    return goal_days, total_days, success_rate