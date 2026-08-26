# personal-fitness-tracker-dashboard
<div align="center">

# 🏃‍♀️ Personal Fitness Tracker Dashboard

### *Log it. Track it. Visualize it.*

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Ops-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge&logo=plotly&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-4C72B0?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</div>

---

## 💭 A Quick Thought

> *"What gets measured, gets managed."* 📈
> Numbers on a spreadsheet don't motivate — a chart that grows with you does. That's the whole idea here. ✨

---

## ✅ Project Overview

**Personal Fitness Tracker Dashboard** is a Python-based console application that helps fitness enthusiasts **log**, **analyze**, and **visualize** their daily activity data. It combines core programming concepts — control structures, OOP, NumPy, Pandas, and Matplotlib/Seaborn — into one clean, functional tool.

Users can input a new activity (type, duration, calories burned), which gets validated and merged with historical data loaded from a CSV file. The tracker then computes health metrics, filters and groups activities, and generates four different visualizations to reveal trends at a glance.

---

## ✨ Key Features

🔹 Input validation using loops and conditional logic (no negative durations/calories allowed)

🔹 Object-oriented design via the `FitnessTracker` class for clean, reusable code

🔹 Loads and merges historical CSV data with new activity logs automatically

🔹 Calculates total & average calories, total & average duration using NumPy

🔹 Filters activities using flexible, custom conditions (type, calorie threshold, date, etc.)

🔹 Groups activities by type to reveal total calories burned per category

🔹 Auto-generates a clean summary fitness report

🔹 Visualizes data with a Bar Chart, Line Graph, Pie Chart, and Correlation Heatmap

🔹 Saves updated dataset back to CSV so no logged activity is ever lost

---

## 🗂️ Project Structure

```
📁 fitness-tracker-dashboard/
│
├── 🐍 fitness_tracker.py         # Main application (FitnessTracker class + logic)
├── 📄 fitness_activities.csv     # Sample dataset (Date, Activity, Duration, Calories)
├── 📘 README.md                  # Project documentation (you're here!)
│
└── 📂 outputs/                   # Auto-generated on run
    ├── 📊 bar_chart.png          # Time spent per activity type
    ├── 📈 line_chart.png         # Calories burned over time
    ├── 🥧 pie_chart.png          # Activity distribution
    └── 🌡️ heatmap.png            # Correlation: duration vs calories
```

---

## ⚙️ How It Works

```
📥 1. Load fitness_activities.csv into a DataFrame
📝 2. Prompt user for a new activity (with validation)
🔗 3. Merge new entry into the dataset
🧮 4. Calculate metrics → Filter → Group → Report
💾 5. Save updated data back to CSV
📊 6. Generate 4 visualizations
```

---

## ▶️ Sample Output

```
Enter Activity Type (Running/Yoga/Cycling/Walking): Running
Enter Duration in minutes: 30
Enter Calories Burned: 300

Activity logged successfully!

--- Fitness Metrics ---
Total Calories: 2880.0
Average Calories: 261.82
Total Duration: 435.0
Average Duration: 39.55
Activity Frequency: 11

Activity Grouping (Total Calories per Activity)
Activity Type
Cycling     760.0
Running    1250.0
Walking     430.0
Yoga        440.0

===== FITNESS REPORT =====
Total Activities: 11
Total Calories: 2880.0
Average Duration: 39.55
Activities Logged: Running, Yoga, Cycling, Walking
```

📊 **Charts generated:** Bar Chart • Line Graph • Pie Chart • Correlation Heatmap
(saved automatically as `.png` files in the project folder)

---

## 🚀 Getting Started

```bash
# 1. Install dependencies
pip install pandas numpy matplotlib seaborn

# 2. Run the tracker
python fitness_tracker.py
```

---

## 🛠️ Built With

| Symbol | Tool | Purpose |
|:---:|------|---------|
| 🐍 | Python | Core programming logic |
| 🐼 | Pandas | Data loading, cleaning, grouping |
| 🔢 | NumPy | Numerical calculations |
| 📊 | Matplotlib | Bar & Line charts |
| 🎨 | Seaborn | Correlation heatmap |

---

## 🤝 Contributing

🍴 Fork this repository

🌿 Create a new branch (`git checkout -b feature/your-feature-name`)

✏️ Make your changes and commit (`git commit -m "Add: your feature"`)

📤 Push to your branch (`git push origin feature/your-feature-name`)

🔃 Open a Pull Request — and I'll review it as soon as I can!

💡 *Even small improvements — a typo fix, a cleaner function, a new chart idea — are genuinely appreciated.*

---

<div align="center">

## 👩‍💻 Author

**Kavita**

### 💬 Feedback

⭐ *Suggestions, bugs, or ideas to improve this dashboard are always welcome — feel free to reach out!*
🙏 *Thank you for checking out this project. 🌸*

![Made with Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-Powered-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Open Source](https://img.shields.io/badge/Open%20Source-Yes-brightgreen?style=for-the-badge)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-orange?style=for-the-badge)
![Maintained](https://img.shields.io/badge/Maintained-Yes-blueviolet?style=for-the-badge)

</div>
