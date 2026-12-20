
import csv
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parents[1]

# Input and output file paths
input_file = project_folder / "input" / "practice-data.csv"
output_file = project_folder / "output" / "truth-table.csv"

# Store calculated results
results = []

# Read original CSV
with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        # Convert binary input strings into integers
        reset = int(row["reset"])
        enable = int(row["enable"])
        input_a = int(row["input_a"])
        input_b = int(row["input_b"])

        # Implement Boolean expression
        output = int(
            (not reset) and enable and input_a and input_b
        )

        # Compare calculated and supplied outputs
        expected = int(row["expected_output"])
        status = "PASS" if output == expected else "FAIL"

        # Store results
        results.append({
            "case_id": row["case_id"],
            "reset": reset,
            "enable": enable,
            "input_a": input_a,
            "input_b": input_b,
            "expected_output": expected,
            "calculated_output": output,
            "status": status
        })

# Save generated truth table
with open(output_file, "w", newline="") as file:
    columns = [
        "case_id", "reset", "enable",
        "input_a", "input_b", "expected_output",
        "calculated_output", "status"
    ]

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(results)

# Display summary
passed = sum(row["status"] == "PASS" for row in results)
failed = len(results) - passed

print("Digital Controller Verification")
print("--------------------------------")
print("Total cases:", len(results))
print("Passed:", passed)
print("Failed:", failed)
print("Truth table saved:", output_file)