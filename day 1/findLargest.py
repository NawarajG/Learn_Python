# Python program to find the largest and smallest number
numbers = []

print("Enter 10 numbers:")

# taking numbers as input 
for i in range(10):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

# Finding largest and smallest numbers
largest = max(numbers)
smallest = min(numbers)

# Displaying the results
print("Largest number is:", largest)
print("Smallest number is:", smallest)