# ORION-study-logic
Simple Python tool to calculate study priorities for exams.

### 🚀 Overview
Project ORION is an initiative to solve the "Overwhelming Schedule" problem that high school and university students face. During my gap year, I developed this mathematical approach to help students decide **what to study first** or **how much time they should dedicate each subject** based on data-driven urgency. Student uploads their timetable, choose the country they study in, and their grade level which will allow ORION to create a personalized study plan based on their weaknesses and strengths, and the curriculum in that country for specific grade choosen.

### 🧠 The Core Logic
The prioritization is calculated using a dynamic formula:
**Priority Score = Difficulty / (Days Left + 0.1)**

- **Difficulty (1-10):** A subjective scale based on the complexity of the subject.
- **Days Left:** The countdown to the exam.
- **The +0.1 Factor:** A mathematical "safety net" to prevent division-by-zero errors on the day of the exam.

### 🛠️ Technology & Skills
- **Language:** Python
- **Focus:** Mathematical Logic, Algorithm Development, Educational Management.
- **Target Audience:** Students (high schoolers for now).

### 📊 Applied Example: Physics vs. History
In the `priority.py` script, I simulated a real-world scenario:
- **Physics:** High difficulty (9/10) and close deadline (5 days) results in a **High Priority Score (1.76)**.
- **History:** Moderate difficulty (4/10) and distant deadline (12 days) results in a **Low Priority Score (0.33)**.

### 🔭 Future Roadmap
- [1] Integration with a Figma-designed User Interface (UI).
- [2] Adding "Volume of Content" as a third variable in the formula.
- [3] Automated schedule generation for 24-hour cycles.
