price = float(input("Price(0 to stop): "))
total = price
items = 0
highest = 0
while price != 0:
    price = float(input("Price(0 to stop): "))
    items += 1
    if items == 0:
        items = 0
        print("no items")
    total += price
    if price > highest:
        highest = price
print("Items:", items)
print("Total:", total)
print("Highest:", highest)