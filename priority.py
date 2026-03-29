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

def get_advice(score):
    if score > 1.5:
        return "CRITICAL: Start studying immediately!"
    elif score > 0.8:
        return "IMPORTANT: Review this soon."
    else:
        return "MODERATE: You have time, but don't forget it."

print(f"Advice for Physics: {get_advice(physics_priority)}")
print(f"Advice for History: {get_advice(history_priority)}")
