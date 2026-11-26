"""Assignment 7: plot student data and explore subject marks and attendance."""

import argparse
from io import StringIO
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


SAMPLE_CSV = """Student,Maths,Python,Attendance,City
Amit,75,80,85,Pune
Bhavna,82,78,90,Mumbai
Chetan,68,70,78,Pune
Diya,90,92,95,Nashik
Esha,72,75,80,Mumbai
Farhan,85,88,92,Pune
"""
NUMERIC_COLUMNS = ["Maths", "Python", "Attendance"]


def load_students(path):
    data = pd.read_csv(path if path is not None else StringIO(SAMPLE_CSV))
    required = ["Student", *NUMERIC_COLUMNS, "City"]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")
    if data.empty or data[required].isna().any().any():
        raise ValueError("Include at least one student and fill all five required columns.")
    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="raise")
    return data


def plot_required(data, correlation):
    # Each figure has its own axes, so the four charts stay separate.
    fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
    ax.plot(data["Student"], data["Python"], marker="o", label="Python")
    ax.set(title="Python Marks of Students", xlabel="Student", ylabel="Python Marks")
    ax.grid(True, alpha=0.3)
    ax.legend()

    fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
    ax.bar(data["Student"], data["Maths"], color="steelblue", label="Maths")
    ax.set(title="Maths Marks of Students", xlabel="Student", ylabel="Maths Marks")
    ax.legend()

    fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
    ax.scatter(data["Maths"], data["Python"], s=70, label="Student")
    ax.set(title="Maths vs Python Marks", xlabel="Maths Marks", ylabel="Python Marks")
    ax.grid(True, alpha=0.3)
    ax.legend()

    fig, ax = plt.subplots(figsize=(6.5, 5), layout="constrained")
    sns.heatmap(correlation, annot=True, fmt=".2f", cmap="Blues", vmin=-1,
                vmax=1, cbar_kws={"label": "Correlation"}, ax=ax)
    ax.set_title("Correlation Heatmap")


def plot_challenge(data):
    fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
    ax.hist(data["Python"], bins="auto", edgecolor="white", label="Python")
    ax.set(title="Distribution of Python Marks", xlabel="Python Marks", ylabel="Students")
    ax.legend()

    fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
    data[["Maths", "Python"]].boxplot(ax=ax)
    ax.set(title="Spread of Maths and Python Marks", xlabel="Subject", ylabel="Marks")

    city_counts = data["City"].value_counts()
    fig, ax = plt.subplots(figsize=(6.5, 5), layout="constrained")
    wedges, _, _ = ax.pie(city_counts, labels=city_counts.index, autopct="%1.1f%%")
    ax.legend(wedges, city_counts.index, title="City", loc="upper left")
    ax.set_title("Students by City")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Path to a student CSV")
    path = parser.parse_args().file
    if path is None:
        name = input("CSV path (press Enter for the supplied sample): ").strip()
        path = Path(name) if name else None

    try:
        data = load_students(path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not load the student data: {error}\n")

    print("Dataset:")
    print(data.to_string(index=False))
    correlation = data[NUMERIC_COLUMNS].corr()
    print("\nCorrelation matrix:")
    print(correlation.round(2))
    print("\nAverages:")
    print(data[NUMERIC_COLUMNS].mean().round(2).to_string())

    plot_required(data, correlation)
    plot_challenge(data)
    plt.show()


if __name__ == "__main__":
    main()
