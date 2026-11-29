user_input = input("Enter integers separated by space: ").split()
list_of_integers = [int(i) for i in user_input]
print(list_of_integers)

biggest_int = max(list_of_integers)
smallest_int = min(list_of_integers)

biggest_dif = biggest_int - smallest_int

print("The maximum difference is the list is: ", biggest_dif)