password1 = "password"
password2 = "1234"
score = 0
pw = input("Enter your password: ")
if pw == password1 or pw == password2 and len(pw) >= 8 and len(pw) <= 12:
    score= len(pw) + 1
    print(score, "excellent")
elif len(pw) >= 8:
    score+=1
    print("strong password!!")
else:
    score+= 0
    print("try again!!")