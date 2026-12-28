def discount(price, age):
    if age < 12 or age >= 65:
        return 50000
    else:
        return 67000
total = 0
for i in range(4):
    price = float(input("price: "))
    total += 1
    print(total)