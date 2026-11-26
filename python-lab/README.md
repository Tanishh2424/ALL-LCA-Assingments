# Python Programming Lab — Assignments 5, 6 and 7

| Assignment | Program | Try it |
| --- | --- | --- |
| 05 · Strings and regular expressions | [validate_string.py](assignment_05/validate_string.py) | Enter `Lab2026` for a valid string. Try `Lab_2026`, a space, or an empty line for an invalid string. |
| 06 · Data preprocessing | [preprocess_data.py](assignment_06/preprocess_data.py) | Explore a CSV or Excel table, remove incomplete and duplicate records, fill missing values, and filter students by marks. |
| 07 · Data visualization | [visualize_data.py](assignment_07/visualize_data.py) | Load the six students from the worksheet. Plot their marks, attendance correlations, and city counts. |

## Run in VS Code

Open this folder in VS Code and select a Python 3.11 or 3.12 interpreter. Open **Terminal → New Terminal**. Assignment 5 uses only the standard library. For assignments 6 and 7, install the dependencies once.

```sh
python -m pip install -r requirements.txt
```

Run the assignment you want from this folder.

```sh
python assignment_05/validate_string.py
python assignment_06/preprocess_data.py
python assignment_07/visualize_data.py
```

Assignment 6 loads its included sample by default. Assignment 7 asks for a CSV path. Press **Enter** to use its included sample. The charts open together in a desktop Python session.

## Assignment 6 sample

The sample includes a duplicate row for Chetan, a row with a missing student name, a missing mark, and a missing city. The program removes the unnamed row and the duplicate before calculating replacements. It fills Bhavna's mark with the median (75) and Diya's city with the most frequent city (Pune). It then uses `loc` to show students scoring at least 40. Chetan (38) remains in the cleaned table and is excluded from that filtered view.

To try another dataset, pass its path as an argument. CSV, XLS and XLSX are supported. The student-name rule and marks filter apply to tables with the corresponding column names. The program prints its results and leaves your input file available for another run.

```sh
python assignment_06/preprocess_data.py "path/to/your_file.xls"
```

## Assignment 7 plots

The four required plots show Python marks by student (line), Maths marks by student (bar), Maths versus Python marks (scatter), and correlations among Maths, Python, and Attendance (heatmap). The challenge adds a Python marks histogram, a subject-wise box plot, a city pie chart, and the three column averages.

A custom CSV needs the headers `Student,Maths,Python,Attendance,City`. With the supplied sample, the printed averages are **78.67** for Maths, **80.50** for Python, and **86.67** for Attendance.
