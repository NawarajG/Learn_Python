from datetime import date

def calculate_days_between(date_str1: str, date_str2: str) -> int:
    """Calculates the absolute number of days between two dates in YYYY-MM-DD format."""
    try:
        # Parse the input strings into structural date objects
        d1 = date.fromisoformat(date_str1)
        d2 = date.fromisoformat(date_str2)
        
        # Subtracting dates returns a timedelta object
        delta = d2 - d1
        
        # Return the absolute value so order of input dates doesn't matter
        return abs(delta.days)
        
    except ValueError:
        raise ValueError("Incorrect date format! Please use the 'YYYY-MM-DD' structure.")

# ---- Test execution ----
start_date = "2026-01-01"
end_date = "2026-09-26"  # Current year timeline reference

days = calculate_days_between(start_date, end_date)
print(f"Total duration between {start_date} and {end_date}: {days} days")
# Output: Total duration between 2026-01-01 and 2026-09-26: 268 days
