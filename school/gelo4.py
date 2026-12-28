def Integer(mark):
    if mark > 80:
        return "distinction"
    elif mark >= 50:
        return "pass"
    else:
        return 'fail'
for i in range(5):
    mark = int(input("Mark: "))
    print(Integer(mark))
