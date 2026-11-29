# Determine if an integer is even or odd without using the modulo (%) operator.
def is_even_bitwise(n: int) -> bool:
    """Returns True if the number is even, False if odd."""
    # 5  in binary is 0101 -> 0101 & 0001 = 0001 (1) -> Odd
    # 4  in binary is 0100 -> 0100 & 0001 = 0000 (0) -> Even
    return (n & 1) == 0

# ---- Test execution ----
print(f"Is 42 even? {is_even_bitwise(42)}")  # True
print(f"Is 77 even? {is_even_bitwise(77)}")  # False
print(f"Is -5 even? {is_even_bitwise(-5)}")  # False (Works perfectly with negative values)
