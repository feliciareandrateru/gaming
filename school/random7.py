age = int(input("Enter your age: "))
weekendprice = 10000
age1 = 25000
age2 = 50000
age3 = 30000
weekend = input("Weekend (yes/no): ")

if age <= 5 and weekend == "yes":
    print("Price: free")
elif age >= 5 and age <= 17 and weekend == "yes":
    week = weekendprice + age1
    print("Price: ", week)
elif age >= 18 and age <= 65 and weekend == "yes":
    week = weekendprice + age2
    print("Price: ", week)
elif age >= 65 and weekend == "yes":
    week = weekendprice + age3
    print("Price: ", week)
elif weekend == "no":
    if age <= 5:
        print("Price: free")
    elif age >= 5 and age <= 17:
        print("Price: ", age1)
    elif age >= 18 and age <= 65:
        print("Price: ", age2)
    elif age >= 65:
        print("Price: ", age3)
