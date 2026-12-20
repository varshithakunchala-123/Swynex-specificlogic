
import csv
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parents[1]

# Locate the original CSV file
file_path = project_folder / "input" / "practice-data.csv"

# Open and read the CSV file
with open(file_path, "r", newline="") as file:
    reader = csv.DictReader(file)

    # Display column names
    print("Column Names:")
    print(reader.fieldnames)

    # Read all records
    records = list(reader)

    # Display total number of records
    print("\nTotal Records:", len(records))

    # Display first five records
    print("\nFirst Five Records:")

    for row in records[:5]:
        print(row)