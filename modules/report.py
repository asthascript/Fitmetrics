import os


def generate_report(
    analysis,
    score,
    risk,
    insights,
    average_bmi,
    bmi_category,
    goal_days,
    total_days,
    success_rate,
    sleep_quality
):

    os.makedirs("reports", exist_ok=True)

    with open("reports/health_report.txt", "w") as file:

        file.write("========== FITMETRICS REPORT ==========\n\n")

        for key, value in analysis.items():
            file.write(f"{key:<20}: {value}\n")

        file.write("\n")

        file.write(f"Health Score       : {score}/100\n")
        file.write(f"Risk Level         : {risk}\n\n")
        file.write(f"Average BMI       : {average_bmi}\n")
        file.write(f"BMI Category      : {bmi_category}\n\n")
        file.write(f"Goal Steps        : 10000\n")
        file.write(f"Goal Achieved     : {goal_days}/{total_days} Days\n")
        file.write(f"Success Rate      : {success_rate}%\n\n")
        file.write("SLEEP QUALITY\n")

        for level, days in sleep_quality.items():
         file.write(f"{level:<12}: {days} Days\n")

        file.write("\n")

        file.write("Recommendations\n")
        file.write("-------------------------\n")

        for item in insights:
            file.write(f"- {item}\n")

    print("\nReport generated successfully!")