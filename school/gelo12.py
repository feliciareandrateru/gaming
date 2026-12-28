def fahrenheit(celcius):
    return celcius * 9 /  5 + 32
    
for i in range(3):
    c = float(input("Celcius: "))
    print(round(fahrenheit(c), 1))
