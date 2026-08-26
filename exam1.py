"""
Personal Fitness Tracker Dashboard
-----------------------------------
Logs, analyzes, and visualizes fitness activity data using
Control Structures, OOP, NumPy, Pandas, Matplotlib & Seaborn.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

CSV_FILE = "exam1.csv"

class FitnessTracker:

    def __init__(self, csv_path):
        self.df = pd.read_csv(
            csv_path,
            parse_dates=["Date"],
            skipinitialspace=True,
        )

        self.df["Calories per Minute"] = (
            self.df["Calories Burned"] / self.df["Duration"]
        )

    def log_activity(self, activity_type, duration, calories):
        new_entry = {
            "Date": pd.Timestamp.today().normalize(),
            "Activity Type": activity_type,
            "Duration": duration,
            "Calories Burned": calories,
            "Calories per Minute": calories / duration,
        }

        self.df = pd.concat(
            [self.df, pd.DataFrame([new_entry])],
            ignore_index=True
        )

        print("\nActivity logged successfully!")

    def calculate_metrics(self):
        calories = np.array(self.df["Calories Burned"])
        durations = np.array(self.df["Duration"])

        print("\n--- Fitness Metrics ---")
        print("Total Calories:", np.sum(calories))
        print("Average Calories:", round(np.mean(calories), 2))
        print("Total Duration:", np.sum(durations))
        print("Average Duration:", round(np.mean(durations), 2))
        print("Activity Frequency:", len(self.df))

    def filter_activities(self, condition):
        """
        condition: a callable that takes the DataFrame and
        returns a boolean mask, e.g.:
            lambda df: df["Calories Burned"] > 300
            lambda df: df["Activity Type"] == "Running"
        """
        result = self.df[condition(self.df)]
        print("\nFiltered Activities")
        print(result)
        return result

    def group_activities(self):
        result = self.df.groupby("Activity Type")["Calories Burned"].sum()
        print("\nActivity Grouping (Total Calories per Activity)")
        print(result)
        return result

    def generate_report(self):
        print("\n===== FITNESS REPORT =====")
        print("Total Activities:", len(self.df))
        print("Total Calories:", self.df["Calories Burned"].sum())
        print("Average Duration:", round(self.df["Duration"].mean(), 2))
        print("Activities Logged:", ", ".join(self.df["Activity Type"].unique()))

    def save(self, csv_path=CSV_FILE):
        self.df.to_csv(csv_path, index=False)

def get_user_activity():
    activity = input("Enter Activity Type (Running/Yoga/Cycling/Walking): ")

    while True:
        try:
            duration = float(input("Enter Duration in minutes: "))
            if duration > 0:
                break
            print("Duration must be positive!")
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            calories = float(input("Enter Calories Burned: "))
            if calories > 0:
                break
            print("Calories must be positive!")
        except ValueError:
            print("Please enter a valid number.")

    return activity, duration, calories

def main():
    tracker = FitnessTracker(CSV_FILE)

    activity, duration, calories = get_user_activity()
    tracker.log_activity(activity, duration, calories)

    print("\nFull Fitness Data")
    print(tracker.df)

    tracker.calculate_metrics()

    tracker.filter_activities(lambda df: df["Calories Burned"] > 300)

    tracker.group_activities()

    tracker.generate_report()

    tracker.save()

    plt.figure(figsize=(6, 4))
    tracker.df.groupby("Activity Type")["Duration"].sum().plot(kind="bar", color="skyblue")
    plt.title("Time Spent on Activities")
    plt.xlabel("Activity Type")
    plt.ylabel("Total Duration (minutes)")
    plt.tight_layout()
    plt.savefig("bar_chart.png")
    plt.show()

    plt.figure(figsize=(6, 4))
    daily = tracker.df.groupby("Date")["Calories Burned"].sum().reset_index()
    plt.plot(daily["Date"], daily["Calories Burned"], marker="o")
    plt.title("Calories Burned Over Time")
    plt.xlabel("Date")
    plt.ylabel("Calories")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("line_chart.png")
    plt.show()

    plt.figure(figsize=(6, 6))
    tracker.df["Activity Type"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Activity Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("pie_chart.png")
    plt.show()

    plt.figure(figsize=(6, 4))
    corr = tracker.df[["Duration", "Calories Burned", "Calories per Minute"]].corr()
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Fitness Data Correlation")
    plt.tight_layout()
    plt.savefig("heatmap.png")
    plt.show()

if __name__ == "__main__":
    main()