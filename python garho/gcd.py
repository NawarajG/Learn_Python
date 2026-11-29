def calculate_gcd(a: int, b: int) -> int:
    """Calculates the GCD of two integers using Euclid's loop algorithm."""
    # Ensure inputs are whole integers
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Inputs must be integers.")
        
    # Convert numbers to positive values (GCD is always a positive integer)
    a, b = abs(a), abs(b)
    
    # Iterative loop using remainder reduction
    while b != 0:
        # a becomes b, and b becomes the remainder of a divided by b
        a, b = b, a % b
        
    return a

# ---- Test Cases ----
print(f"GCD of 48 and 18:   {calculate_gcd(48, 18)}")   # Output: 6
print(f"GCD of 100 and 25:  {calculate_gcd(100, 25)}")  # Output: 25
print(f"GCD of 7 and 13:    {calculate_gcd(7, 13)}")    # Output: 1 (Coprime numbers)
print(f"GCD of -24 and 60:  {calculate_gcd(-24, 60)}")  # Output: 12 (Handles negatives)
