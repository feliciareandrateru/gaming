scores = [72, 55, 90, 38, 64]
largest = scores[0]
for i in range(1, 5):
    if scores[i] > largest:
        largest = scores[i]
print("Largest score:", largest)