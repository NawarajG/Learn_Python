# Read integers continuously from input until the user types 0, then output the average.
def process_inputs_and_average(input_sequence: list) -> float:
    """Simulates reading inputs continuously until 0 is found, then returns the average."""
    total_sum = 0
    count = 0
    
    print("=== Continuous Stream Input Processor ===")
    
    for item in input_sequence:
        try:
            # Simulate terminal input behavior by stringifying and cleaning
            clean_input = str(item).strip()
            
            # Cast text to a floating-point number to support both float/int entries
            number = float(clean_input)
            
            # Breaking Condition milestone
            if number == 0:
                print("Received '0'. Terminating data loop input stream.")
                break
                
            total_sum += number
            count += 1
            print(f"Registered Number: {number} | Current Count: {count}")
            
        except ValueError:
            print(f"⚠️ Warning: Skipped invalid token '{item}'. Please enter real numbers only.")
            continue
            
    # Safeguard against division by zero if no valid entries were input
    if count == 0:
        print("\nResult: No valid numbers were entered before termination.")
        return 0.0
        
    average = total_sum / count
    print(f"\nFinal Summary -> Total Count: {count} | Total Sum: {total_sum} | Average: {average:.2f}")
    return average

# ---- Simulating an Interactive Run ----
# The list below simulates a user typing numbers in the terminal, including a mistake ('abc')
simulated_user_input = [10, 25, "abc", 15, 30, 0, 99, 100]

process_inputs_and_average(simulated_user_input)
