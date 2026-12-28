number1 = int(input("Number 1: "))
number2 = int(input("Number 2: "))
operator = input("Operator (+, -, *, /): ")
if operator == "/":
    answer = number1 / number2
    if number1 == 0 or number2 == 0:
        print("Division by zero is not allowed.")
    else:
        print("Answer: ", answer)
elif operator == "*":
    print("Answer: ",number1 * number2)
elif operator == "-":
    print("Answer: ", number1 - number2)
elif operator == "+":
    print("Answer: ", number1 + number2)
else:
    print("Answer: invalid operator")
