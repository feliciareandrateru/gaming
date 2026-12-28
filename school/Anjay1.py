total = 0
count = 0
mark = int(input("Enter a mark(enter -1 to stop): "))
while mark != -1:
    total = total + mark
    count = count + 1
    mark = int(input("Enter a mark(enter -1 to stop): "))
print("Total:", total)
print("Count:", count)