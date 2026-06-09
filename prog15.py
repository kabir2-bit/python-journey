correct_password = "python123"

password = input("Enter Password: ")

while password != correct_password:
    print("Wrong Password! Try Again.")
    password = input("Enter Password: ")

print("Access Granted!")