# Compute the quotient and remainder of two numbers without using / or %
# linear substraction approach
def compute_division_linear(dividend: int, divisor: int) -> tuple[int, int]:
    # Handle zero division safeguard
    if divisor == 0:
        raise ZeroDivisionError("Division by zero is undefined.")
        
    # Track the sign of the final result
    negative_result = (dividend < 0) ^ (divisor < 0)
    
    # Work strictly with absolute positive values for execution loop
    current_dividend = abs(dividend)
    current_divisor = abs(divisor)
    
    quotient = 0
    
    # Keep subtracting divisor until the remaining value is smaller than divisor
    while current_dividend >= current_divisor:
        current_dividend -= current_divisor
        quotient += 1
        
    remainder = current_dividend
    
    # Adjust signs if original inputs were negative
    if negative_result:
        quotient = -quotient
        
    # If the original dividend was negative, standard math flips the remainder sign
    if dividend < 0:
        remainder = -remainder
        
    return quotient, remainder

# ---- Test execution ----
div, rem = compute_division_linear(23, 5)
print(f"23 divided by 5 -> Quotient: {div}, Remainder: {rem}")
# Output: 23 divided by 5 -> Quotient: 4, Remainder: 3

# ----------------------------------------------------------------------------------------------------
# bit shifting approach
def compute_division_fast(dividend: int, divisor: int) -> tuple[int, int]:
    if divisor == 0:
        raise ZeroDivisionError("Division by zero.")
        
    is_negative = (dividend < 0) ^ (divisor < 0)
    
    current_dividend = abs(dividend)
    current_divisor = abs(divisor)
    
    quotient = 0
    
    # Shift divisor up dynamically to subtract large chunks
    for i in range(31, -1, -1):
        if (current_divisor << i) <= current_dividend:
            current_dividend -= (current_divisor << i)
            quotient |= (1 << i)
            
    remainder = current_dividend
    
    if is_negative:
        quotient = -quotient
    if dividend < 0:
        remainder = -remainder
        
    return quotient, remainder

# ---- Test execution ----
div, rem = compute_division_fast(105, 10)
print(f"105 divided by 10 -> Quotient: {div}, Remainder: {rem}")
# Output: 105 divided by 10 -> Quotient: 10, Remainder: 5
