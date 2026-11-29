def get_bmi_category(bmi: float) -> str:
    """Categorizes the BMI score based on WHO standards."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25.0:
        return "Normal weight"
    elif 25.0 <= bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"

def calculate_bmi(weight: float, height: float, unit_system: str = "metric") -> tuple[float, str]:
    """Calculates BMI and returns a tuple of (bmi_value, category)."""
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive, non-zero numbers.")
    
    system = unit_system.strip().lower()
    
    if system == "metric":
        # weight in kg, height in meters
        bmi = weight / (height ** 2)
    elif system == "imperial":
        # weight in lbs, height in inches
        bmi = (weight / (height ** 2)) * 703
    else:
        raise ValueError("Unsupported unit system. Use 'metric' or 'imperial'.")
        
    return bmi, get_bmi_category(bmi)

# ---- Testing the Calculator ----
try:
    # Example 1: Metric (70 kg, 1.75 meters)
    bmi1, cat1 = calculate_bmi(70, 1.75, "metric")
    print(f"Metric Client -> BMI: {bmi1:.1f} ({cat1})")
    
    # Example 2: Imperial (160 lbs, 68 inches)
    bmi2, cat2 = calculate_bmi(160, 68, "imperial")
    print(f"Imperial Client -> BMI: {bmi2:.1f} ({cat2})")

except ValueError as e:
    print(f"Configuration Error: {e}")
