def analyze_sleep_quality(df):
    """
    Categorizes sleep quality based on
    number of sleeping hours.
    """

    excellent = (df["Sleep_Hours"] >= 8).sum()

    good = (
        (df["Sleep_Hours"] >= 7)
        &
        (df["Sleep_Hours"] < 8)
    ).sum()

    poor = (df["Sleep_Hours"] < 7).sum()

    return {
        "Excellent": excellent,
        "Good": good,
        "Poor": poor
    }