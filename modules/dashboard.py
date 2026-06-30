from datetime import datetime


def display_dashboard(
    analysis,
    score,
    risk,
    average_bmi,
    bmi_category,
    goal_days,
    total_days,
    success_rate,
    sleep_quality,
    insights,
    data
):
    """
    Displays the complete FitMetrics dashboard.
    """

    print("\n" + "=" * 60)
    print("                 FITMETRICS DASHBOARD")
    print("=" * 60)

    print(f"\n📅 Report Generated : {datetime.now().strftime('%d-%m-%Y %H:%M')}")

    print("\n---------------- HEALTH STATISTICS ----------------")

    print(f"👣 Average Steps        : {analysis['Average Steps']}")
    print(f"😴 Average Sleep        : {analysis['Average Sleep']} hrs")
    print(f"🔥 Average Calories     : {analysis['Average Calories']}")
    print(f"💧 Average Water Intake : {analysis['Average Water']} L")
    print(f"⚖ Average Weight       : {analysis['Average Weight']} kg")

    print("\n---------------- PERFORMANCE ----------------")

    print(f"🏋 Workout Days         : {analysis['Workout Days']}")
    print(f"🏆 Best Day             : {analysis['Best Day']}")
    print(f"📉 Worst Day            : {analysis['Worst Day']}")

    print("\n---------------- HEALTH STATUS ----------------")

    print(f"💯 Health Score         : {score}/100")
    print(f"🛡 Risk Level           : {risk}")
    print(f"🧮 Average BMI          : {average_bmi}")
    print(f"📊 BMI Category         : {bmi_category}")

    print("\n---------------- GOAL TRACKER ----------------")

    print(f"🎯 Goal Achievement     : {goal_days}/{total_days} Days")
    print(f"📈 Success Rate         : {success_rate}%")

    print("\n---------------- SLEEP QUALITY ----------------")

    for level, days in sleep_quality.items():
        print(f"{level:<12}: {days} Days")

    print("\n---------------- RECOMMENDATIONS ----------------")

    for tip in insights:
        print(f"✔ {tip}")

    print("\n" + "=" * 60)