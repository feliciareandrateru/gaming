whole_number = int(input("Enter a whole number: "))
digit = 0
while whole_number > 0:
    digit += whole_number % 10
    whole_number //= 10
print("Digit sum:", digit)