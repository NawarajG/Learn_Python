# Find the roots of a quadratic equation based on the discriminant value
import cmath
import math

def find_quadratic_roots(a: float, b: float, c: float) -> tuple:
    """Calculates the roots of a quadratic equation based on the discriminant."""
    # Quadratic equation edge case: 'a' cannot be zero (otherwise it's a linear equation)
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero in a quadratic equation.")
        
    # 1. Compute the Discriminant
    discriminant = (b ** 2) - (4 * a * c)
    
    # 2. Evaluate based on the discriminant value
    if discriminant > 0:
        # Two distinct real roots
        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return "Two Real Roots", (round(root1, 2), round(root2, 2))
        
    elif discriminant == 0:
        # One repeated real root
        root = -b / (2 * a)
        return "One Repeated Real Root", (round(root, 2),)
        
    else:
        # Two complex roots (using cmath for imaginary numbers)
        root1 = (-b + cmath.sqrt(discriminant)) / (2 * a)
        root2 = (-b - cmath.sqrt(discriminant)) / (2 * a)
        
        # Format complex numbers to 2 decimal places cleanly
        r1_fmt = complex(round(root1.real, 2), round(root1.imag, 2))
        r2_fmt = complex(round(root2.real, 2), round(root2.imag, 2))
        return "Two Complex Roots", (r1_fmt, r2_fmt)

# ---- Test System Logs ----
scenarios = [
    (1, -5, 6),   # D = 25 - 24 = 1   (Two Real Roots: 3, 2)
    (1, -4, 4),   # D = 16 - 16 = 0   (One Real Root: 2)
    (1, 2, 5)     # D = 4 - 20 = -16  (Two Complex Roots: -1+2j, -1-2j)
]

print("=== Quadratic Equation Root Matrix ===")
for a, b, c in scenarios:
    nature, roots = find_quadratic_roots(a, b, c)
    print(f"Equation ({a}x² + {b}x + {c} = 0) -> {nature}: {roots}")
