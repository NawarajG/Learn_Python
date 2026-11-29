def duration_to_seconds(hours: int, minutes: int, seconds: int) -> int:
    """Converts a duration of hours, minutes, and seconds into total seconds."""
    # Intermediate Validation: Ensure no negative increments are provided
    if hours < 0 or minutes < 0 or seconds < 0:
        raise ValueError("Time components cannot be negative values.")
        
    # Math extraction
    total_seconds = (hours * 3600) + (minutes * 60) + seconds
    return total_seconds

# ---- Test Cases ----
try:
    h, m, s = 2, 45, 30
    result = duration_to_seconds(h, m, s)
    print(f"{h}h {m}m {s}s is equal to: {result:,} seconds")
    # Output: 2h 45m 30s is equal to: 9,930 seconds
    
    # Testing another scenario (e.g., 24 hours)
    print(f"24 hours in seconds: {duration_to_seconds(24, 0, 0):,} seconds")
    # Output: 24 hours in seconds: 86,400 seconds

except ValueError as e:
    print(f"Validation Error: {e}")
