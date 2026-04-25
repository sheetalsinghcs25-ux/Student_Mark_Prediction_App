import pandas as pd
import numpy as np

# Random seed (same output ke liye)
np.random.seed(42)

data = []

for i in range(200):  # 200 rows generate karega
    study_hours = np.random.randint(1, 10)
    attendance = np.random.randint(50, 100)
    prev_marks = np.random.randint(40, 95)
    sleep_hours = np.random.randint(4, 9)

    # Logic (realistic relation)
    final_marks = (
        study_hours * 5 +
        attendance * 0.3 +
        prev_marks * 0.5 +
        sleep_hours * 2 +
        np.random.randint(-5, 5)  # thoda randomness
    )

    # Limit marks between 0–100
    final_marks = max(0, min(100, final_marks))

    data.append([study_hours, attendance, prev_marks, sleep_hours, int(final_marks)])

# DataFrame
df = pd.DataFrame(data, columns=[
    "Study Hours",
    "Attendance",
    "Previous Marks",
    "Sleep Hours",
    "Final Marks"
])

# Save CSV
df.to_csv("student_data.csv", index=False)

print("✅ New dataset created: student_data.csv")