marks = [45, 72, 38, 91, 50, 64, 29, 83, 57, 40]
largest = marks[0]
for i in range(1, len(marks)):
    if marks[i] > largest:
        largest = marks[i]
print(f"Largest mark: {largest}")
print(f"box number: {len(marks)}")