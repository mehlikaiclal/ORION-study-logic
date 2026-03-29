# Simple prioritization logic for ORION
# Goal: To help students decide what to study first.

def get_priority(subject, days_left, difficulty):
    # Higher score means higher priority
    # Logic: Difficulty (1-10) / Days Left
    score = difficulty / (days_left + 0.1) 
    return round(score, 2)

# Testing my logic with my current exams:
print("ORION Priority Scores:")

physics_priority = get_priority("Physics", 5, 9)
print(f"Priority Score for Physics: {physics_priority}")

history_priority = get_priority("History", 12, 4)
print(f"Priority Score for History: {history_priority}")
