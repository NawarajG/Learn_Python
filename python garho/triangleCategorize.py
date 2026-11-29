# Determine if three side lengths form an equilateral, isosceles, or scalene triangle.
def classify_triangle(a: float, b: float, c: float) -> str:
    """Validates and classifies a triangle based on its side lengths."""
    # 1. Edge Case: Ensure all dimensions are strictly positive numbers
    if a <= 0 or b <= 0 or c <= 0:
        return "Invalid: Side lengths must be greater than zero."
        
    # 2. Structural Check: Verify the Triangle Inequality Theorem
    if (a + b <= c) or (a + c <= b) or (b + c <= a):
        return "Invalid: These sides cannot physically form a triangle."
        
    # 3. Categorization Logic using unique set properties
    # A set eliminates duplicates. 
    unique_sides_count = len({a, b, c})
    
    if unique_sides_count == 1:
        return "Equilateral Triangle"
    elif unique_sides_count == 2:
        return "Isosceles Triangle"
    else:
        return "Scalene Triangle"

# ---- Test Cases ----
test_scenarios = [
    (5, 5, 5),   # All equal
    (5, 5, 8),   # Two equal
    (3, 4, 5),   # All different (Right triangle)
    (1, 2, 5),   # Invalid (1 + 2 is not > 5)
    (0, 4, 5)    # Zero boundary edge case
]

print("--- Triangle Classification Matrix ---")
for s1, s2, s3 in test_scenarios:
    result = classify_triangle(s1, s2, s3)
    print(f"Sides ({s1}, {s2}, {s3}) -> Result: {result}")

