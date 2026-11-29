def classify_character(char: str) -> str:
    # Validation: Ensure it is exactly one character long
    if len(char) != 1:
        raise ValueError("Invalid input! Please provide exactly one character.")
        
    if char.isupper():
        return "Uppercase Letter"
    elif char.islower():
        return "Lowercase Letter"
    elif char.isdigit():
        return "Numeric Digit"
    elif char.isspace():
        return "Whitespace Space"
    else:
        return "Special Symbol"

# ---- Test Runs ----
test_cases = ["G", "m", "7", "$", " ", "InvalidLongString"]

for t in test_cases:
    try:
        print(f"Character: '{t}' -> Classification: {classify_character(t)}")
    except ValueError as e:
        print(f"Error on '{t}': {e}")
