# Create a small standalone example that demonstrates Variables, data types, input/output and operators. Include at
# least two normal cases and one edge case. Predict the output before running it, then add a short dry run explaining
# how the important variables change

# 1. Input & Type Conversion
item_name = input("Enter item name: ")
price = float(input("Enter item price: "))
quantity = int(input("Enter quantity: "))

# 2. Operators (Arithmetic & Comparison)
subtotal = price * quantity
gets_discount = subtotal >= 50.0  # Boolean check
discount = subtotal * 0.10 if gets_discount else 0.0
final_total = subtotal - discount

# 3. Output
print(f"Item: {item_name}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Discount Applied: {gets_discount}")
print(f"Final Total: ${final_total:.2f}")

