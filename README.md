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

## 📦 Requirements

| Requirement | Version / Details |
|:---:|---|
| 🐍 Python | 3.8 or higher |
| 🐼 pandas | Latest stable |
| 🔢 numpy | Latest stable |
| 📊 matplotlib | Latest stable |
| 🎨 seaborn | Latest stable |
| 💻 OS | Windows / macOS / Linux |

---

## 📊 Dataset Details

The tracker reads from `fitness_activities.csv`, which follows this schema:

| Column | Type | Description |
|:---:|:---:|---|
| 📅 `Date` | `YYYY-MM-DD` | The day the activity was performed |
| 🏷️ `Activity Type` | `string` | Running, Yoga, Cycling, or Walking |
| ⏱️ `Duration` | `float` | Minutes spent on the activity |
| 🔥 `Calories Burned` | `float` | Calories burned during the activity |

A `Calories per Minute` column is auto-calculated at runtime — it's never stored raw in the CSV as an input, only derived.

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

## 🎯 Learning Outcomes

This project was built to practice and demonstrate:

📌 Using **loops & conditionals** for real-world input validation

📌 Designing a clean **class-based (OOP)** structure around a real use case

📌 Performing **numerical analysis** with NumPy (sums, means, arrays)

📌 **Loading, merging, grouping, and filtering** real data with Pandas

📌 Building **multiple chart types** with Matplotlib & Seaborn

📌 Writing code that's modular enough to extend later (e.g., new activity types, new metrics)

---

## 🔮 Future Enhancements

🚧 Add a GUI (Tkinter / Streamlit) instead of console-only input

🚧 Support editing or deleting a previously logged activity

🚧 Add weekly / monthly trend summaries, not just overall totals

🚧 Set personal goals (e.g., calorie targets) and track progress against them

🚧 Export the fitness report as a PDF summary

🚧 Add multi-user support with separate logs per person

---

## ❓ FAQ

**Q: What happens if I enter a negative duration or calorie value?**
A: The program keeps asking until a valid positive number is entered — it won't crash or accept bad data.

**Q: Does logging a new activity overwrite my old data?**
A: No. The new entry is merged with the existing CSV data, and the full (old + new) dataset is saved back.

**Q: Can I use my own CSV file instead of the sample one?**
A: Yes — just make sure it follows the same column structure (`Date`, `Activity Type`, `Duration`, `Calories Burned`) and matches the filename in the script.

**Q: Why does the heatmap look mostly meaningless with very little data?**
A: Correlation needs a reasonable number of data points to be meaningful — the more activities logged, the more insightful the heatmap becomes.

---

## 📜 License

This project is open-sourced under the **MIT License** — free to use, modify, and share with credit. 📝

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
