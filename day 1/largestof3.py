def find_largest_nested(a: float, b: float, c: float) -> float:
    """Finds the largest of three numbers using nested if-else structures."""
    if a >= b:
        # If 'a' is greater than or equal to 'b', check 'a' against 'c'
        if a >= c:
            return a
        else:
            return c
    else:
        # If 'b' is greater than 'a', check 'b' against 'c'
        if b >= c:
            return b
        else:
            return c

# ---- Test Cases ----
print(f"Largest (10, 20, 15) -> {find_largest_nested(10, 20, 15)}")  # b is largest
print(f"Largest (35, 12, 18) -> {find_largest_nested(35, 12, 18)}")  # a is largest
print(f"Largest (7, 14, 99)   -> {find_largest_nested(7, 14, 99)}")   # c is largest
print(f"Largest (5, 5, 2)     -> {find_largest_nested(5, 5, 2)}")     # Handling duplicates
