# Map an integer score (0–100) to a letter grade (A, B, C, D, F).
def map_score_to_grade(score: int) -> str:
    """Maps an academic score between 0 and 100 to a standard letter grade."""
    # 1. Type verification
    if not isinstance(score, int):
        raise TypeError("Score must be a whole integer.")
        
    # 2. Boundary scale validation
    if score < 0 or score > 100:
        raise ValueError("Invalid score! Score must be strictly between 0 and 100.")
    
    # 3. Cascading evaluation order (High to Low)
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

# ---- Testing the Mapping Function ----
test_scores = [95, 82, 70, 64, 45]

print("--- Grade Report ---")
for s in test_scores:
    print(f"Score: {s} -> Grade: {map_score_to_grade(s)}")

# ---- Error Handling Verification ----
print("\n--- Validation Logs ---")
for bad_input in [105, -5, "ninety"]:
    try:
        map_score_to_grade(bad_input) # type: ignore
    except (ValueError, TypeError) as e:
        print(f"Rejected '{bad_input}': {e}")
