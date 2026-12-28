word = input("word: ")
Palindrome = True
length = len(word)
for i in range(length):
    if word[i] != word[length - 1 - i]:
        Palindrome = False
        break
if Palindrome:
    print("Palindrome")
else:
    print("Not a Palindrome")