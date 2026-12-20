
import csv
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parents[1]

input_file = project_folder / "input" / "validation-test-data.csv"

required_fields = ["reset", "enable", "input_a", "input_b"]

valid_records = 0
invalid_records = 0

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        errors = []

        # Check each required input
        for field in required_fields:

            value = row[field].strip()

            if value == "":
                errors.append(field + " is missing")

            elif value not in ["0", "1"]:
                errors.append(field + " must be 0 or 1")

        # Display validation result
        if errors:
            invalid_records += 1
            print(row["case_id"], "INVALID:", errors)

        else:
            valid_records += 1
            print(row["case_id"], "VALID")

print("\nValidation Summary")
print("------------------")
print("Valid records:", valid_records)
print("Invalid records:", invalid_records)