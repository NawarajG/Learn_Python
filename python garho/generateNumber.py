# Generate a random integer between a customized minimum and maximum value.
# pythonic waay
import random

def generate_random_int(min_val: int, max_val: int) -> int:
    """Generates an inclusive random integer between min_val and max_val."""
    # Boundary validation safeguard
    if min_val > max_val:
        raise ValueError("Minimum value cannot be greater than the maximum value.")
        
    return random.randint(min_val, max_val)

# ---- Testing the Generator ----
try:
    low = 10
    high = 50
    result = generate_random_int(low, high)
    print(f"Random number between {low} and {high}: {result}")
    
except ValueError as e:
    print(f"Boundary Error: {e}")


# ----------------------------------------------------------------------------------------------
import random

# Generates a random EVEN number between 10 and 100 (100 is excluded)
random_even = random.randrange(10, 100, 2)
print(f"Random even number: {random_even}")
