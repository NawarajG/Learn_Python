# Print all prime numbers within a specified user range
import math
def is_prime(n: int) -> bool:
    """Checks if a number is prime using the square root rule."""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:  # Exclude all even numbers early
        return False
    # Check odd numbers up to the square root of n
    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False
    return True
def print_primes_in_range(start: int, end: int) -> list[int]:
    """Finds all prime numbers between start and end inclusive."""
    if start > end:
        raise ValueError("Start range cannot be greater than end range.")
        
    return [num for num in range(start, end + 1) if is_prime(num)]

# ---- Test run ----
low, high = 10, 50
print(f"Primes between {low} and {high}: {print_primes_in_range(low, high)}")
# Output: [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
