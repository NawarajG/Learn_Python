# Extract individual digits of a 3-digit number and sum them
def sum_digits_math(num: int) -> int:
    # Ensure we work with absolute values if a negative number is passed
    num = abs(num) 
    
    if not (100 <= num <= 999):
        raise ValueError("Please provide a valid 3-digit number.")
    
    # Extraction Logic
    hundreds = num // 100        # Extracts the first digit: 345 // 100 = 3
    tens = (num // 10) % 10      # Extracts the middle digit: 345 // 10 = 34 -> 34 % 10 = 4
    ones = num % 10              # Extracts the last digit: 345 % 10 = 5
    
    return hundreds + tens + ones

# Test execution
number = 345
result = sum_digits_math(number)
print(f"Number: {number} -> Digits: {number//100}, {(number//10)%10}, {number%10} -> Sum: {result}")
# Output: Number: 345 -> Digits: 3, 4, 5 -> Sum: 12
