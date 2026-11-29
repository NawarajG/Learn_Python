def compute_simple_interest(principal: float, rate: float, time: float) -> tuple[float, float]:
    """Returns (interest_earned, total_balance) using simple interest."""
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Inputs must be non-negative values.")
    
    interest = (principal * rate * time) / 100
    total = principal + interest
    return interest, total

def compute_compound_interest(principal: float, rate: float, time: float, compounding_periods: int = 1) -> tuple[float, float]:
    """Returns (interest_earned, total_balance) using compound interest."""
    if principal < 0 or rate < 0 or time < 0 or compounding_periods <= 0:
        raise ValueError("Inputs must be valid non-negative values.")
    
    # Formula: A = P * (1 + R / (n * 100)) ** (n * T)
    total = principal * (1 + rate / (compounding_periods * 100)) ** (compounding_periods * time)
    interest = total - principal
    return interest, total

# ---- Running a Scenario Comparison ----
principal_amt = 10000.0   # $10,000 investment
annual_rate = 7.0         # 7% interest rate
years = 10                # 10 year timeline

si_earned, si_total = compute_simple_interest(principal_amt, annual_rate, years)
ci_earned, ci_total = compute_compound_interest(principal_amt, annual_rate, years, compounding_periods=1) # Compounded Annually

print(f"--- 10-Year Financial Growth Comparison ({annual_rate}% Rate) ---")
print(f"Simple Interest   -> Earned: ${si_earned:,.2f} | Total Balance: ${si_total:,.2f}")
print(f"Compound Interest -> Earned: ${ci_earned:,.2f} | Total Balance: ${ci_total:,.2f}")
print(f"💡 Compounding earned you an extra ${ci_earned - si_earned:,.2f} over Simple Interest!")
