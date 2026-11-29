#  Print a right-angled triangle pattern of stars (*) with height \[N\].
def print_triangle_pythonic(n: int):
    """Prints a right-angled triangle using string multiplication."""
    if n <= 0:
        print("Height must be a positive integer.")
        return
        
    for i in range(1, n + 1):
        print("*" * i)

# Test run with height 5
print_triangle_pythonic(5)
