
# Digital Controller – VLSI Design Internship

## 1. Project Overview

This project implements a simple digital controller using Boolean logic and Python.

## 2. Inputs and Output

The controller has four binary inputs:

- Reset (R)
- Enable (E)
- Input A
- Input B

The controller produces one output (Y).

## 3. Boolean Expression

Y = NOT Reset AND Enable AND Input A AND Input B

## 4. Tools Used

- Python
- Visual Studio Code
- Microsoft Excel

## 5. Project Folder Details

- input: Original CSV datasets.
- output: Generated truth table.
- python: Python programs.
- evidence: Validation and execution screenshots.
- simulation: Reserved for optional circuit simulation.

## 6. Implementation

Python reads the input CSV file, calculates the output using Boolean logic, and compares the calculated output with the expected output.

## 7. Verification Results

Total test cases: 16
Passed: 16
Failed: 0

## 8. Validation Results

Test 1: Normal input – VALID.
Test 2: Missing input – INVALID.
Test 3: Constraint violation – INVALID.

All three validation tests produced the expected results.

## 9. Assumptions

- All inputs must be binary (0 or 1).
- Reset is assumed to be active-HIGH.
- The supplied dataset represents combinational logic.
- No clock input was specified in the supplied dataset.

## 10. Conclusion

The digital controller was successfully implemented and verified using Python. All 16 test cases passed.