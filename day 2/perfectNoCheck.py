# Check if an integer is a Perfect Number.
import math

def is_perfect_number(n: int) -> bool:
    """Returns True if n is a perfect number using an optimized square root divisor loop."""
    # 1. Edge Case: Numbers less than or equal to 1 cannot be perfect numbers
    if n <= 1:
        return False
        
    # Start the sum with 1, as 1 is a proper divisor for every integer > 1
    divisor_sum = 1
    
    # 2. Loop only up to the square root of n
    limit = math.isqrt(n)
    
    for i in range(2, limit + 1):
        if n % i == 0:
            divisor_sum += i  # Add the found divisor
            
            # If the matching divisor pair is different, add it too
            # Example: For 28, if i=2, then 28//2 = 14 is also a divisor
            paired_divisor = n // i
            if paired_divisor != i:
                divisor_sum += paired_divisor
                
    # 3. Verify if the accumulated sum matches the original number
    return divisor_sum == n

# ---- Test Execution ----
test_numbers = [6, 28, 496, 8128, 12, 100]

print("=== Perfect Number Analysis Matrix ===")
for num in test_numbers:
    status = "✅ Perfect Number" if is_perfect_number(num) else "❌ Not Perfect"
    print(f"Number: {num:<5} -> Result: {status}")
