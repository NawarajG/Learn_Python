def check_vowel_or_consonant(char: str) -> str:
    # 1. Clean the input by stripping whitespace
    char = char.strip()
    
    # 2. Validation: Ensure it is exactly 1 single character and belongs to the alphabet
    if len(char) != 1 or not char.isalpha():
        raise ValueError("Invalid input! Please enter exactly one alphabetic letter.")
    
    # 3. Convert to lowercase to make the check case-insensitive
    char_lower = char.lower()
    
    # 4. Evaluation using a set lookup
    vowels = {'a', 'e', 'i', 'o', 'u'}
    
    if char_lower in vowels:
        return f"'{char}' is a Vowel."
    else:
        return f"'{char}' is a Consonant."

# ---- Test Cases ----
test_inputs = ["A", "g", "z", "E", "5", "apple"]

for item in test_inputs:
    try:
        result = check_vowel_or_consonant(item)
        print(result)
    except ValueError as e:
        print(f"Error on '{item}': {e}")
