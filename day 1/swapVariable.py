# Initial values
a = 10
b = 20

# Swapping operation
a, b = b, a

print(f"After swap: a = {a}, b = {b}")
# Output: After swap: a = 20, b = 10


# -------------------------------------------------------------------
# Initial values
a = 10
b = 20

# Swapping operations
a = a + b  # a becomes 30 (10 + 20)
b = a - b  # b becomes 10 (30 - 20)
a = a - b  # a becomes 20 (30 - 10)

print(f"After swap: a = {a}, b = {b}")
# Output: After swap: a = 20, b = 10
