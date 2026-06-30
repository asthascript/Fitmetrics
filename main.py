from modules.data_loader import load_data
from modules.cleaner import clean_data
from modules.analyzer import analyze_data
from modules.scorer import calculate_health_score
from modules.insights import generate_insights
from modules.report import generate_report
from modules.bmi import calculate_bmi
from modules.goal_tracker import calculate_goal_achievement
from modules.sleep_analysis import analyze_sleep_quality
from modules.dashboard import display_dashboard


FILE_PATH = "data/health_data.csv"

# Load dataset
data = load_data(FILE_PATH)

# Clean dataset
data = clean_data(data)

# Analyze
analysis = analyze_data(data)

# Score
score, risk = calculate_health_score(data)

#bmi
average_bmi, bmi_category = calculate_bmi(data)

#goal
goal_days, total_days, success_rate = calculate_goal_achievement(data)

#sleep
sleep_quality = analyze_sleep_quality(data)

# Insights
insights = generate_insights(data)

# Generate report
generate_report(analysis, score, risk, insights, average_bmi, bmi_category, goal_days, total_days, success_rate, sleep_quality)

display_dashboard(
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
)