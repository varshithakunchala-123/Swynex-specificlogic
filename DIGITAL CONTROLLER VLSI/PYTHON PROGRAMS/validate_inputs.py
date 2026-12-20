
def validate_binary_input(value, field_name):

    # Check whether the input is empty
    if value == "":
        return False, field_name + " is missing"

    # Check whether the input is 0 or 1
    if value not in ["0", "1"]:
        return False, field_name + " must be 0 or 1"

    return True, "Valid input"


# Test 1: Normal input
print("TEST 1: Normal Input")
print(validate_binary_input("1", "reset"))

# Test 2: Missing input
print("\nTEST 2: Missing Input")
print(validate_binary_input("", "input_a"))

# Test 3: Constraint violation
print("\nTEST 3: Invalid Input")
print(validate_binary_input("2", "reset"))