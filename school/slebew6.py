sentence = input("Enter a sentence: ")
for i in range(len(sentence)):
    if sentence[i] == " ":
        space += 1
print("words:", space + 1)