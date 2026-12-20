
# Design Assumptions and Limitations

## 1. Input Assumptions

- Reset is a binary input.
- Enable is a binary input.
- Input A is a binary input.
- Input B is a binary input.
- All inputs accept only 0 or 1.

## 2. Reset Assumption

Reset is assumed to be active-HIGH.

When Reset = 1, the output is 0.

When Reset = 0, the controller evaluates the other inputs.

## 3. Clock Assumption

The supplied dataset does not contain a clock input.

Therefore, this project implements combinational logic based on the supplied data. No clocked operation is claimed.

## 4. Boolean Logic

Y = NOT Reset AND Enable AND Input A AND Input B

## 5. Limitations

- This is a Python-based logic implementation.
- No physical hardware was constructed.
- No clocked circuit behaviour was tested.
- The design was verified against the supplied 16 test cases.