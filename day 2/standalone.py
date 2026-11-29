'''
Create a small standalone example that demonstrates Conditional statements and Boolean logic. Include at least
two normal cases and one edge case. Predict the output before running it, then add a short dry run explaining how
the important variables change
'''
def get_ticket_price(age, is_student):
    # Edge Case: Invalid negative age
    if age < 0:
        return "Invalid age"
    
    # Normal Case 1: Child or Senior discount (uses 'or')
    elif age <= 12 or age >= 65:
        price = 5
        
    # Normal Case 2: Student discount for adults (uses 'and')
    elif age > 12 and is_student:
        price = 8
        
    # Default Case: Standard adult price
    else:
        price = 12
        
    return f"Ticket Price: ${price}"

# Running the test cases
print("Case 1 (Normal - Senior):", get_ticket_price(70, False))
print("Case 2 (Normal - Student):", get_ticket_price(20, True))
print("Case 3 (Edge - Negative Age):", get_ticket_price(-5, True))




'''
2. Predicted Output (Before Running)
• Case 1 (Normal - Senior): Ticket Price: $5
• Case 2 (Normal - Student): Ticket Price: $8
• Case 3 (Edge - Negative Age): Invalid age

3. Short Dry Run (Tracking Variables & Logic)

Let's trace how the variables and Boolean checks change during each call:
• Trace 1: get_ticket_price(70, False) (Normal Case)
	• Initial State: age = 70, is_student = False.
	• Check 1: age < 0 evaluates to False.
	• Check 2: age <= 12 or age >= 65 becomes False or True, which evaluates to True.
	• Variable Change: price is created and assigned the value 5.
	• Result: Skips the remaining blocks and returns "Ticket Price: $5".
• Trace 2: get_ticket_price(20, True) (Normal Case)
	• Initial State: age = 20, is_student = True.
	• Check 1 & 2: Both evaluate to False.
	• Check 3: age > 12 and is_student becomes True and True, which evaluates to True.
	• Variable Change: price is created and assigned the value 8.
	• Result: Skips else and returns "Ticket Price: $8".
• Trace 3: get_ticket_price(-5, True) (Edge Case)
	• Initial State: age = -5, is_student = True.
	• Check 1: age < 0 evaluates to True.
	• Variable Change: None. The price variable is never created because the function exits early.
	• Result: Immediately returns "Invalid age", preventing a negative age from accidentally triggering the age <= 12 child discount.
'''