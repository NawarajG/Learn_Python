# 1. Traffic Light
light = "green"
if light == "green":
    print("Go!")
else:
    print("Stop!")

# 2. Alarm Clock
time = "6:00 AM"
if time == "6:00 AM":
    print("Ring! Wake up!")
else:
    print("Zzz... Sleep.")

# 3. Exam Grade
score = 75
if score >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")

# 4. Phone Battery
battery = 12
if battery < 15:
    print("Power Saver Mode ON")
else:
    print("Normal Mode")

# 5. Movie Ticket
age = 20
if age >= 18:
    print("Ticket issued. Enjoy the movie!")
else:
    print("Too young for this movie.")

# 6. ATM Cash
balance = 1000
withdraw_amount = 1500
if balance >= withdraw_amount:
    print("Cash dispensed!")
else:
    print("Error: Insufficient funds.")

# 7. Online Shopping
bill_amount = 650
if bill_amount > 500:
    print("Free Delivery applied!")
else:
    print("Adding 50 delivery fee.")

# 8. WiFi Connection
is_connected = True
if is_connected:
    print("Streaming video...")
else:
    print("Please check your internet connection.")

# 9. Password Login
entered_password = "wrong_password"
correct_password = "secret_code"
if entered_password == correct_password:
    print("Welcome back!")
else:
    print("Wrong password. Try again.")

# 10. Game Over
health = 0
if health <= 0:
    print("Game Over!")
else:
    print("Keep playing!")
