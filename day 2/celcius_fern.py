def celsius_to_fahrenheit(celsius: float) -> float:
    """Converts Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Converts Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9

# ---- Testing the Functions ----
c_val = 37.0  # Normal human body temperature
f_val = 98.6

print(f"{c_val}°C is equal to {celsius_to_fahrenheit(c_val):.1f}°F")
print(f"{f_val}°F is equal to {fahrenheit_to_celsius(f_val):.1f}°C")

# Output:
# 37.0°C is equal to 98.6°F
# 98.6°F is equal to 37.0°C


# -----------------------------------------------------------------------------------
try:
    choice = input("Type 'C' to convert to Celsius or 'F' to convert to Fahrenheit: ").strip().upper()
    
    if choice not in ['C', 'F']:
        raise ValueError("Invalid choice! Please enter only 'C' or 'F'.")
        
    temp = float(input("Enter the temperature value: "))
    
    if choice == 'C':
        # User wants result in Celsius, meaning input is in Fahrenheit
        result = fahrenheit_to_celsius(temp)
        print(f"Result: {temp}°F = {result:.2f}°C")
    else:
        # User wants result in Fahrenheit, meaning input is in Celsius
        result = celsius_to_fahrenheit(temp)
        print(f"Result: {temp}°C = {result:.2f}°F")

except ValueError as e:
    print(f"Error: {e}. Please enter numeric values for temperature.")
