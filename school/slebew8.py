password = input("Enter a password: ")
has_capital = False
has_digit = False
for i in range(len(password)):
    ch = password[i]
    if ch == ch.upper() and ch != ch.lower():
        has_capital = True
    if ch >= "0" and ch <= "9":
        has_digit = True
if len(password) >= 8 and has_capital and has_digit:
    print("Strong")
else:
    print("Weak")