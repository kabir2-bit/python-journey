correct_password = "python123"

attempts = 0

while attempts < 3:
    password = input("Enter Password: ")

    if password == correct_password:
        print("Access Granted!")
        break

    attempts += 1
    print("Wrong Password!")

if attempts == 3:
    print("Account Locked!")