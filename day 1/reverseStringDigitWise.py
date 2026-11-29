# Reverse an integer digits-wise without converting it to a string.
def reverse_integer(num: int) -> int:
    """Reverses the digits of an integer mathematically without string conversion."""
    # Preserve the sign profile of the original input number
    sign = -1 if num < 0 else 1
    current_num = abs(num)
    reversed_num = 0
    
    # Extraction loop
    while current_num > 0:
        # 1. Extract the last digit: e.g., 123 % 10 = 3
        last_digit = current_num % 10
        
        # 2. Append digit to the running total (shift existing digits left)
        reversed_num = (reversed_num * 10) + last_digit
        
        # 3. Strip the last digit off the number: e.g., 123 // 10 = 12
        current_num //= 10
        
    final_result = sign * reversed_num
    
    # Optional Interview Safeguard: Enforce 32-bit signed integer boundaries
    # (Commonly required on LeetCode / competitive environments)
    if final_result < -2**31 or final_result > 2**31 - 1:
        return 0
        
    return final_result

# ---- Test Execution ----
print(f"Reversing 1234:  {reverse_integer(1234)}")   # Output: 4321
print(f"Reversing -567:  {reverse_integer(-567)}")   # Output: -765
print(f"Reversing 120:   {reverse_integer(120)}")    # Output: 21 (Leading zero drops naturally)
print(f"Reversing 0:     {reverse_integer(0)}")      # Output: 0
