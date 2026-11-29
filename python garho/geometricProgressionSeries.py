# Compute the sum of a geometric progression series up to \[N\] terms.
def sum_gp_loop(a: float, r: float, n: int) -> float:
    """Computes the sum of a GP series using a standard for loop."""
    if n <= 0:
        raise ValueError("The number of terms (N) must be a positive integer.")
        
    total_sum = 0.0
    current_term = a
    
    for _ in range(n):
        total_sum += current_term
        current_term *= r  # Generate the next term in the sequence
        
    return total_sum

def sum_gp_formula(a: float, r: float, n: int) -> float:
    """Computes the sum of a GP series instantly using the mathematical formula."""
    if n <= 0:
        raise ValueError("The number of terms (N) must be a positive integer.")
        
    # Edge case safeguard: Division by zero occurs if r == 1 in the standard formula
    if r == 1:
        return a * n
        
    return a * (1 - (r ** n)) / (1 - r)

# ---- Running both methods ----
first_term = 2.0
ratio = 3.0
terms = 5

loop_res = sum_gp_loop(first_term, ratio, terms)
form_res = sum_gp_formula(first_term, ratio, terms)

print(f"--- GP Sum Calculation (a={first_term}, r={ratio}, n={terms}) ---")
print(f"Iterative Loop Result:  {loop_res:.2f}")
print(f"Mathematical Formula:   {form_res:.2f}")
# Series: 2 + 6 + 18 + 54 + 162 = 242
