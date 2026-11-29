# Find the factorial of a given integer using a loop.
def calculate_factorial(n: int) -> int:
    """Calculates the factorial of an integer iteratively using a while loop."""
    # 1. Type validation safeguard
    if not isinstance(n, int):
        raise TypeError("Factorial input must be a whole integer.")
        
    # 2. Domain restriction check
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
        
    # 3. Mathematical base identity states (0! = 1 and 1! = 1)
    if n in (0, 1):
        return 1
        
    result = 1
    current = 2
    
    # 4. Multiplicative Accumulation Loop
    while current <= n:
        result *= current
        current += 1
        
    return result

# ---- Test Execution Cases ----
test_values = [0, 1, 5, 10]

print("=== Factorial Iteration Output ===")
for val in test_values:
    print(f"Factorial of {val}! = {calculate_factorial(val):,}")

# ---- Large Input Handling Validation ----
large_val = 50
print(f"\nFactorial of {large_val}! (No recursion limit crashes): \n{calculate_factorial(large_val)}")
