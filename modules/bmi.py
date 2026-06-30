import numpy as np


def calculate_bmi(df):
    """
    Calculates BMI for each record and returns
    average BMI and BMI category.
    """

    height_m = df["Height_cm"] / 100

    df["BMI"] = (
        df["Weight_kg"] /
        np.square(height_m)
    ).round(2)

    average_bmi = round(df["BMI"].mean(), 2)

    if average_bmi < 18.5:
        category = "Underweight"
    elif average_bmi < 25:
        category = "Normal Weight"
    elif average_bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return average_bmi, category