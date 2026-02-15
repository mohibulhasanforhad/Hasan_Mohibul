username = "admin"
password = "python123"
attempts = 0

while attempts < 3:
    u = input("Username: ")
    p = input("Password: ")

    if u == username and p == password:
        print("Welcome!")
        break
    else:
        print("Invalid login")
        attempts += 1

if attempts == 3:
    print("Account locked")