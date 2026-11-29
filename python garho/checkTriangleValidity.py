def is_valid_by_angles(a: float, b: float, c: float) -> bool:
    """Validates a triangle based on its three internal angles."""
    # Every angle must be greater than 0
    if a <= 0 or b <= 0 or c <= 0:
        return False
    # Sum must equal exactly 180 degrees
    return (a + b + c) == 180.0

def is_valid_by_sides(a: float, b: float, c: float) -> bool:
    """Validates a triangle based on the Triangle Inequality Theorem."""
    # Side lengths must be positive numbers
    if a <= 0 or b <= 0 or c <= 0:
        return False
    # Check all three triangle inequality conditions
    return (a + b > c) and (a + c > b) and (b + c > a)

# ---- Test Execution ----
print("--- Angle Validation ---")
print(f"Angles (60, 60, 60): {is_valid_by_angles(60, 60, 60)}")   # True
print(f"Angles (90, 45, 50): {is_valid_by_angles(90, 45, 50)}")   # False (Sums to 185)
print(f"Angles (180, 0, 0):  {is_valid_by_angles(180, 0, 0)}")    # False (0 degree angles invalid)

print("\n--- Side Validation ---")
print(f"Sides (3, 4, 5):     {is_valid_by_sides(3, 4, 5)}")       # True (Right triangle)
print(f"Sides (1, 2, 5):     {is_valid_by_sides(1, 2, 5)}")       # False (1 + 2 is not > 5)
print(f"Sides (10, 5, 5):    {is_valid_by_sides(10, 5, 5)}")     # False (Degenerate triangle: 5 + 5 is equal to 10, not greater)
