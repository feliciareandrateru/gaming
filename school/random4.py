tax_rate = 0.10
item = input("item: ")
price = float(input("price: "))
quantity = int(input("quantity: "))
print("item:", item)
subtotal = price * quantity
print("Subtotal: $", subtotal)
tax = subtotal * tax_rate
print(tax_rate, "tax: $", tax)
total = subtotal + tax
print("Total: $", total)

