temperatures = [0.0] * 7
total = 0
for i in range(7):
    temperatures[i] = float(input(f"Enter the temperature for day {i + 1}: "))
    total += temperatures[i]
    average = total / 7
print(f"Temperatures for the week: {total}")
print(f"Average temperature for the week: {average}")
