numbers = [10,20,30,40,50]

target = 30
found = False

for number in numbers:
    if number == target:
        found = True
        break
print(found)