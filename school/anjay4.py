password = "python123"
password = input("Enter password: ")
total = 0
while password != "python123":
    password = input("Enter password: ")
    print("wrong password")
    total += 1
print("Access granted.", total)