# Calculate employee net salary based on tax brackets applied to gross income.

def calculate_net_salary(gross_income: float) -> tuple[float, float, float]:
    """Calculates progressive tax deduction and returns (tax_owed, net_salary, effective_rate)."""
    if gross_income < 0:
        raise ValueError("Gross income cannot be a negative amount.")
        
    # Define brackets as tuples: (upper_limit, rate)
    # Using float('inf') for the top bracket ensures all remaining income is caught
    brackets = [
        (10000.0, 0.10),
        (50000.0, 0.15),
        (100000.0, 0.25),
        (float('inf'), 0.30)
    ]
    
    remaining_income = gross_income
    total_tax = 0.0
    previous_limit = 0.0
    
    for limit, rate in brackets:
        if remaining_income <= 0:
            break
            
        # Calculate the size/width of the current tax bracket segment
        bracket_width = limit - previous_limit
        
        # Determine how much taxable income falls into this segment
        taxable_in_bracket = min(remaining_income, bracket_width)
        
        # Accumulate tax for this segment
        total_tax += taxable_in_bracket * rate
        
        # Reduce remaining untaxed income and step up the lower bound limit
        remaining_income -= taxable_in_bracket
        previous_limit = limit

    net_salary = gross_income - total_tax
    effective_rate = (total_tax / gross_income * 100) if gross_income > 0 else 0.0
    
    return total_tax, net_salary, effective_rate

# ---- Test Driver Scenario ----
income = 120000.0  # Gross salary example
tax, net, eff_rate = calculate_net_salary(income)

print(f"--- Comprehensive Payroll Statement ---")
print(f"Gross Income:       ${income:,.2f}")
print(f"Total Tax Deducted: ${tax:,.2f}")
print(f"Net Take-Home Pay:  ${net:,.2f}")
print(f"Effective Tax Rate: {eff_rate:.2f}%\n")
