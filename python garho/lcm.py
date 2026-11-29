# Find the Lowest Common Multiple (LCM) of two numbers using loops.
def find_lcm_linear(num1: int, num2: int) -> int:
    """Finds the LCM of two integers using a brute force linear step loop."""
    if num1 == 0 or num2 == 0:
        return 0  # LCM with zero is defined as zero
        
    a, b = abs(num1), abs(num2)
    
    # Start checking from the maximum of the two numbers
    step = max(a, b)
    current_check = step
    
    while True:
        # If current_check is completely divisible by both numbers, it's the LCM
        if current_check % a == 0 and current_check % b == 0:
            return current_check
        current_check += step

# ---- Test Execution ----
print(f"Linear LCM of 12 and 15: {find_lcm_linear(12, 15)}")  # Output: 60
print(f"Linear LCM of 4 and 6:   {find_lcm_linear(4, 6)}")    # Output: 12
