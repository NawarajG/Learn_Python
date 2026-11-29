inventory = {
    "Keyboard": 10,
    "Mouse": 3,
    "Monitor": 7,
    "Laptop": 2,
    "Headphones": 15
}

total_units = 0
print("===== Inventory Report ===")
for product, quantity in inventory.items():
    print(f"{product}:{quantity}")
    total_units += quantity

    if quantity < 5:
        print(" Warning: Low Stock!")
print("---------------------------------")        
print(f"Total inventory units: {total_units}")
