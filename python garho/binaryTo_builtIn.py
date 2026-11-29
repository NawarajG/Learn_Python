# Accept a string representation of binary and convert it to an integer.

def binary_to_int_builtin(binary_str: str) -> int:
    # Clean structural whitespaces
    clean_str = binary_str.strip()
    
    # Ensure the string contains only valid binary bits '0' or '1'
    if not all(char in '01' for char in clean_str):
        raise ValueError("Invalid binary format! The string must contain only '0' and '1'.")
        
    return int(clean_str, 2)

# Test run
print(binary_to_int_builtin("1010"))  # Output: 10
print(binary_to_int_builtin("11011")) # Output: 27


# --------------------------------------------------------------------------------------------
def binary_to_int_manual(binary_str: str) -> int:
    clean_str = binary_str.strip()
    
    if not all(char in '01' for char in clean_str) or len(clean_str) == 0:
        raise ValueError("Invalid binary format.")
        
    decimal_total = 0
    power = 0
    
    # Traverse the string backwards (from right-most bit to left-most bit)
    for char in reversed(clean_str):
        if char == '1':
            decimal_total += 2 ** power
        power += 1
        
    return decimal_total

# Test run
print(binary_to_int_manual("1111")) # Output: 15 (1 + 2 + 4 + 8)
