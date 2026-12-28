number = 7
guesses = 0
while True:
    num = int(input("Guess the number: "))
    guesses += 1
    if num > number:
        print("Too high")
    elif num < number:
        print("Too low")
    else:
        print("Correct, your gusses: ", guesses)
        break
