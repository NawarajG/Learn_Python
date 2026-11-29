#  Determine the quadrant of a coordinate point (x, y).

def determine_quadrant(x: float, y: float) -> str:
    """Returns the quadrant or location of a coordinate point (x, y)."""
    # Handle the origin boundary edge case
    if x == 0 and y == 0:
        return "Origin"
        
    # Handle points lying directly on the axes
    elif x == 0:
        return "On the Y-Axis"
    elif y == 0:
        return "On the X-Axis"
        
    # Determine Quadrants based on signs
    elif x > 0 and y > 0:
        return "Quadrant I"
    elif x < 0 and y > 0:
        return "Quadrant II"
    elif x < 0 and y < 0:
        return "Quadrant III"
    else:  # x > 0 and y < 0
        return "Quadrant IV"

# ---- Test Cases Execution ----
coordinates = [
    (5, 5),    # Q1
    (-3, 8),   # Q2
    (-4, -4),  # Q3
    (2, -7),   # Q4
    (0, 0),    # Origin
    (0, 5),    # Y-axis
    (-2, 0)    # X-axis
]

print("--- Coordinate Placement Report ---")
for x_val, y_val in coordinates:
    location = determine_quadrant(x_val, y_val)
    print(f"Point ({x_val}, {y_val}) -> Located: {location}")
