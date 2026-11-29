# Construct a multiplication table up to 12 for any input number.
def print_multiplication_table(num: float):
    """Generates a clearly formatted multiplication table up to 12."""
    print(f"=== Multiplication Table for {num} ===")
    
    for i in range(1, 13):
        result = num * i
        
        # Intermediate Formatting Optimization:
        # :>2 aligns the loop index to the right with a width of 2 spaces
        # :>6.2f aligns the result to the right with a width of 6 spaces and 2 decimal places
        if isinstance(num, int) or result.is_integer():
            print(f"{num} x {i:>2} = {int(result):>4}")
        else:
            print(f"{num} x {i:>2} = {result:>7.2f}")
            
    print("=" * 30 + "\n")

# ---- Test Execution ----
# Test with an integer
print_multiplication_table(7)

# Test with a floating-point number
print_multiplication_table(5.5)
