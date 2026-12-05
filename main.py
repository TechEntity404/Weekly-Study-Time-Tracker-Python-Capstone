import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "study_log.csv"

DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# OOP: Class and Object
class StudySession:

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def show(self):
        print(self.day, self.subject, self.minutes)


# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["day", "subject", "minutes"])
    except FileExistsError:
        pass


# Read data from CSV file
def load_sessions():
    sessions = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                session = StudySession(
                    row["day"],
                    row["subject"],
                    int(row["minutes"])
                )
                sessions.append(session)

    except FileNotFoundError:
        create_file()

    return sessions


# Add a new study session
def add_session():
    print("\nADD STUDY SESSION")

    try:
        daynum = int(input("Enter day (1 Monday - 7 Sunday): "))
        if daynum < 1 or daynum > 7:
            print("Invalid day!")
            return

        day = DAYS[daynum - 1]

        subject = input("Enter subject: ").strip()
        if subject == "":
            print("Subject cannot be empty!")
            return

        minutes = int(input("Enter study time in minutes: "))
        if minutes <= 0:
            print("Minutes must be greater than zero!")
            return

        session = StudySession(day, subject.title(), minutes)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                session.day,
                session.subject,
                session.minutes
            ])

        print("Study session added successfully!")

    except ValueError:
        print("Please enter valid numbers.")


# Display all saved sessions
def view_sessions():
    sessions = load_sessions()
    if len(sessions) == 0:
        print("\nNo study records found.")
        return

    print("\nSAVED STUDY SESSIONS")
    print("-------------------------------")
    for session in sessions:
        session.show()


# Display weekly summary
def show_summary():
    sessions = load_sessions()

    if len(sessions) == 0:
        print("\nNo data available.")
        return

    minutes = np.array([s.minutes for s in sessions])

    print("\nWEEKLY STUDY SUMMARY")
    print("-------------------------------")
    print("Total study time:", np.sum(minutes), "minutes")
    print("Average time:", round(np.mean(minutes), 2), "minutes")
    print("Longest session:", np.max(minutes), "minutes")
    print("Total sessions:", len(sessions))

    records = []

    for s in sessions:
        records.append({
            "day": s.day,
            "subject": s.subject,
            "minutes": s.minutes
        })

    df = pd.DataFrame(records)

    # Group study time by subject
    print("\nSUBJECT-WISE STUDY TIME")
    subject_total = df.groupby("subject")["minutes"].sum()
    print(subject_total)

    # Group study time by day
    print("\nDAY-WISE STUDY TIME")
    day_total = df.groupby("day")["minutes"].sum()

    for day in DAYS:
        print(day, ":", day_total.get(day, 0), "minutes")

    # Pandas statistical summary
    print("\nSTATISTICAL SUMMARY")
    print(df["minutes"].describe())


# Display charts
def display_charts():
    sessions = load_sessions()

    if len(sessions) == 0:
        print("\nNo data available for charts.")
        return

    records = []

    for s in sessions:
        records.append({
            "day": s.day,
            "subject": s.subject,
            "minutes": s.minutes
        })

    df = pd.DataFrame(records)

    # Subject-wise bar chart
    subject_total = df.groupby("subject")["minutes"].sum()

    plt.bar(subject_total.index, subject_total.values)
    plt.title("Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Minutes")
    plt.show()

    # Day-wise line chart
    day_total = df.groupby("day")["minutes"].sum()
    day_total = day_total.reindex(DAYS, fill_value=0)

    plt.plot(day_total.index, day_total.values, marker="o")
    plt.title("Daily Study Time")
    plt.xlabel("Day")
    plt.ylabel("Minutes")
    plt.grid(True)
    plt.show()


# Main menu
def main():
    create_file()

    while True:
        print("\n===== WEEKLY STUDY TIME TRACKER =====")
        print("1. Add Study Session")
        print("2. View Saved Sessions")
        print("3. Weekly Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_session()

        elif choice == "2":
            view_sessions()

        elif choice == "3":
            show_summary()

        elif choice == "4":
            display_charts()

        elif choice == "5":
            print("Thank you for using the Study Time Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped.")
    finally:
        print("Program closed.")
