correct_password = "python123"
password = input("Enter Password: ")

while password != correct_password:
    print("Incorrect password")
    password = input("Try again: ")

print("Login Successful")