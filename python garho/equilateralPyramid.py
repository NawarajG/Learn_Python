# Print an equilateral pyramid pattern of stars with height \[N\].
def print_pyramid_pythonic(n: int):
    """Prints an equilateral star pyramid using string multiplication."""
    if n <= 0:
        raise ValueError("Pyramid height must be a positive integer.")
        
    for i in range(n):
        spaces = " " * (n - 1 - i)
        stars = "*" * (2 * i + 1)
        print(spaces + stars)

# Test run with height 4
print_pyramid_pythonic(4)
