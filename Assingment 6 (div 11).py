"""Assignment 6: explore and clean one CSV or Excel table using Pandas."""

import argparse
from io import StringIO
from pathlib import Path

import pandas as pd


SAMPLE_CSV = """Student,Marks,City
Amit,75,Pune
Bhavna,,Mumbai
Chetan,38,Pune
Diya,90,
Chetan,38,Pune
Esha,72,Mumbai
Farhan,85,Pune
,99,Nashik
"""


def load_table(path):
    if path is None:
        return pd.read_csv(StringIO(SAMPLE_CSV))
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    if path.suffix.lower() in {".xls", ".xlsx"}:
        return pd.read_excel(path)
    raise ValueError("Choose a .csv, .xls or .xlsx file.")


def clean_table(data):
    # Treat blank cells as missing and discard rows with no usable data.
    data = data.replace(r"^\s*$", pd.NA, regex=True).dropna(how="all")
    if "Student" in data.columns:
        data = data.dropna(subset=["Student"])
    if "Marks" in data.columns:
        data = data.copy()
        data["Marks"] = pd.to_numeric(data["Marks"], errors="coerce")

    # Keep the first copy so repeated rows do not affect the median or mode.
    duplicate_rows = data.duplicated()
    print("Duplicate rows removed:", duplicate_rows.sum())
    data = data.drop(index=data.index[duplicate_rows]).copy()

    for column in data:
        if not data[column].isna().any():
            continue
        known = data[column].dropna()
        if known.empty:
            continue  # An entirely missing column has no value to learn from.
        if pd.api.types.is_numeric_dtype(known):
            replacement = known.median()
        else:
            replacement = known.mode().iloc[0]
        data[column] = data[column].fillna(replacement)

    return data.reset_index(drop=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path)
    path = parser.parse_args().file
    try:
        data = load_table(path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not read the table: {error}\n")

    print("First five rows:")
    print(data.head())
    print("\nColumn types and non-missing counts:")
    data.info()
    print("\nSummary statistics:")
    print(data.describe(include="all"))
    print("\nMissing values in each column:")
    print(data.isna().sum())

    cleaned = clean_table(data)
    print("\nCleaned table:")
    print(cleaned.to_string(index=False))

    if {"Student", "Marks"}.issubset(cleaned.columns):
        passing = cleaned.loc[cleaned["Marks"] >= 40, ["Student", "Marks"]]
        print("\nStudents scoring at least 40:")
        print(passing.to_string(index=False))


if __name__ == "__main__":
    main()
