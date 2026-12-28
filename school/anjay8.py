n = int(input("Number: "))
flag = False
for i in range(2, n-1):
    if n % i == 0:
        print("not a prime number")
        flag = True
if flag == False:
    print("prime number") 