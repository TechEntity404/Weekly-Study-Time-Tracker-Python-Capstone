# Weekly Study Time Tracker

**CSE101 – Programming for Problem Solving Using Python**

## 1. Project Overview

The Weekly Study Time Tracker is a menu-driven Python application that helps users record and monitor their daily study time throughout the week.

Users can add study sessions, view previously saved records, calculate weekly statistics, and display graphical representations of their study habits.

The program stores all study records in a CSV file, so the information remains available even after the program is closed.

## 2. Objectives

- Record daily study sessions and subjects.
- Store study information permanently using a CSV file.
- Calculate total, average, and maximum study time.
- Compare study time across different subjects and days.
- Display study statistics using graphs.
- Apply Python programming concepts through a practical project.

## 3. Features

1. **Add Study Session:** Enter the day, subject, and time spent studying.
2. **View Saved Sessions:** Display all previously recorded study sessions.
3. **Weekly Summary:** Calculate total study time, average session time, longest session, and total sessions.
4. **Display Charts:** Generate subject-wise bar charts and day-wise line charts.
5. **CSV Storage:** Automatically create and update the `study_log.csv` file.
6. **Input Validation:** Handle invalid day numbers, empty subjects, and invalid study durations.

## 4. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| CSV | Reading and writing study records |
| NumPy | Numerical calculations |
| Pandas | Data organization and analysis |
| Matplotlib | Graphical representation |

## 5. Python Concepts Used

| Concept | Implementation |
|---|---|
| Variables and Data Types | Storing day, subject, minutes and menu choices |
| Conditional Statements | `if`, `elif`, `else` |
| Loops | `while` and `for` |
| Data Structures | Lists, tuples and dictionaries |
| Functions | Dividing the program into reusable functions |
| OOP | `StudySession` class and its objects |
| Constructor | `__init__()` |
| Instance Variables | `self.day`, `self.subject`, `self.minutes` |
| Methods | `show()` |
| File Handling | CSV reading and writing |
| Exception Handling | `try`, `except`, `finally` |
| NumPy | `array()`, `sum()`, `mean()`, `max()` |
| Pandas | `DataFrame()`, `groupby()`, `describe()` |
| Matplotlib | `bar()`, `plot()`, `show()` |

## 6. Project Structure

After running the program, the project folder will contain:

```text
Weekly-Study-Time-Tracker/
│
├── main.py
├── study_log.csv
└── README.md
```

- `main.py` – Main Python program.
- `study_log.csv` – Stores all study session records.
- `README.md` – Project documentation.

The CSV file is automatically created when the program runs for the first time.

## 7. Requirements

Before running the project, make sure you have:

- Python 3 installed.
- VS Code or any Python-supported editor.
- Internet access for installing the required libraries.

### Required Python Libraries

- NumPy
- Pandas
- Matplotlib

The `csv` module is included in Python, so it does not need to be installed separately.

## 8. Setup and Installation

### Step 1: Install Python

Download and install Python 3 from:

https://www.python.org/downloads/

Check whether Python is installed:

```bash
python --version
```

### Step 2: Open the Project Folder

Open the folder containing `main.py` in VS Code.

Open the integrated terminal.

### Step 3: Install Required Libraries

Run the following command:

```bash
python -m pip install numpy pandas matplotlib
```

### Step 4: Run the Program

Execute:

```bash
python main.py
```

The program will automatically create the CSV file if it does not already exist.

## 9. Program Menu

When the program starts, the following menu appears:

```text
===== WEEKLY STUDY TIME TRACKER =====

1. Add Study Session
2. View Saved Sessions
3. Weekly Summary
4. Display Charts
5. Exit

Enter your choice:
```

Select an option by entering a number between 1 and 5.

## 10. Sample Data

The following sample records can be used to test the program:

| Day | Subject | Minutes |
|---|---|---:|
| Monday | Python | 45 |
| Monday | Mathematics | 40 |
| Tuesday | Physics | 35 |
| Tuesday | Python | 50 |
| Wednesday | Mathematics | 45 |
| Wednesday | Python | 40 |
| Thursday | Physics | 35 |
| Thursday | Python | 45 |
| Friday | Mathematics | 40 |
| Friday | Python | 60 |
| Friday | Physics | 25 |
| Saturday | Python | 40 |

**Note:** These are sample records for testing. They can be entered through option 1 or added directly to the CSV file after the header row.

## 11. Testing and Results

The following test cases can be performed to verify the program.

| Test Case | Input / Action | Expected Result |
|---|---|---|
| Add valid session | Monday, Python, 45 | Session saved successfully |
| View records | Select option 2 | All saved sessions displayed |
| Invalid day | Enter 8 | Invalid day message displayed |
| Empty subject | Press Enter without a subject | Subject cannot be empty message |
| Invalid minutes | Enter letters instead of a number | Invalid input message displayed |
| Zero or negative minutes | Enter 0 or -10 | Minutes must be greater than zero |
| Weekly summary | Select option 3 | Study statistics displayed |
| Display charts | Select option 4 | Bar and line charts displayed |
| Missing CSV file | Run without `study_log.csv` | A new CSV file is created |
| Exit program | Select option 5 | Program closes successfully |

### Sample Test Results

Using the 12 sample records above, the expected summary is:

| Statistic | Result |
|---|---:|
| Total study time | 500 minutes |
| Average session time | 41.67 minutes |
| Longest session | 60 minutes |
| Total sessions | 12 |
| Different subjects | 3 |

## 12. Graphical Outputs

The program generates two graphical representations:

**1. Subject-wise Bar Chart**

Compares the total study time spent on Python, Mathematics, and Physics.

**2. Day-wise Line Chart**

Shows the total study time recorded for each day of the week and helps identify changes in daily study activity.

Both charts are displayed using Matplotlib.

## 13. Observations

1. **Subject-wise Observation:** Python has the highest total study time among the three subjects in the sample dataset, with 280 minutes.

2. **Day-wise Observation:** Friday has the highest recorded study time, with 125 minutes, indicating that it was the most active study day in the sample dataset.

## 14. Conclusion

The Weekly Study Time Tracker demonstrates how Python can be used to develop a simple data-management application.

It combines basic programming, object-oriented programming, file handling, exception handling, numerical analysis, data processing, and visualization.

The project provides a practical understanding of how study records can be stored, analyzed, and presented in a meaningful way using Python.

## 15. Future Improvements

- Add weekly and monthly comparisons.
- Include subject-wise study goals.
- Generate downloadable study reports.
- Add a graphical user interface.
- Display study progress over multiple weeks.

---

**Project:** Weekly Study Time Tracker  
**Name:** Anshul Jain  
**Roll No.:** 2601410019                         
**Program:** Btech Cse CyberSecurity                         
**Course:** CSE101 – Programming for Problem Solving Using Python           
**Language:** Python 3  
**Storage:** CSV File