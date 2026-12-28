total = 0
neg = 0
pos = 0
for i in range(10):
    number = int(input("enter a number: "))
    if number > 0:
        pos += 1
    elif number == 0:
        total += 1
    else:
        neg += 1
print(total)
print(neg)
print(pos)
