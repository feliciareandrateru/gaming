points = [0] * 4
index = int(input("Enter the index: "))
if index >= 1 and index <= 4:
    points[index - 1] = float(input("Enter the point: "))
else:
    print("Invalid index")
print("Points:", points)