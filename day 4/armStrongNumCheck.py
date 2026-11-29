#  Check if an integer is an Armstrong number.
import math

def is_armstrong_number(num: int) -> bool:
    """Returns True if num is an Armstrong number using pure mathematics."""
    # Negative numbers cannot be Armstrong numbers by standard definition
    if num < 0:
        return False
    if num == 0:
        return True
        
    # Step 1: Count the total number of digits mathematically
    # log10(153) is ~2.18 -> int is 2 -> + 1 = 3 digits
    total_digits = int(math.log10(num)) + 1
    
    running_total = 0
    temp_num = num
    
    # Step 2: Extract digits and compute power accumulations
    while temp_num > 0:
        digit = temp_num % 10
        running_total += digit ** total_digits
        temp_num //= 10
        
    # Step 3: Compare results
    return running_total == num

# ---- Test Execution ----
test_cases = [153, 9, 370, 9474, 123, 456]

print("=== Armstrong Number Analysis ===")
for item in test_cases:
    status = "✅ True" if is_armstrong_number(item) else "❌ False"
    print(f"Number: {item:<5} -> Armstrong? {status}")
