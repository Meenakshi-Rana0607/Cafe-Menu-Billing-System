# Item names
h = 'Burger'
i = 'Momos'
j = 'Sandwich'
k = 'Pizza'
l = 'Chowmien'

# Prices
menu = {
    h: 50,
    i: 70,
    j: 60,
    k: 110,
    l: 90
}

# Display Menu
print("    Twinkle Food Place")
print('         MENU')
print('    Items      Price ')
print(f" 1. {h:<10} ₹{menu[h]}")
print(f" 2. {i:<10} ₹{menu[i]}")
print(f" 3. {j:<10} ₹{menu[j]}")
print(f" 4. {k:<10} ₹{menu[k]}")
print(f" 5. {l:<10} ₹{menu[l]}")

print("\nPlease place your order. Type '6' to complete the order.\n")

# To store the final bill
total = 0
order_summary = {}

while True:
    choice = input(
        "Enter choice:\n"
        "1 for Burger\n"
        "2 for Momos\n"
        "3 for Sandwich\n"
        "4 for Pizza\n"
        "5 for Chowmien\n"
        "6 to Complete Order\n"
        "Your choice: "
    )

    if choice == '6':
        print("\nOrder Complete!\n")
        break

    if choice not in ['1', '2', '3', '4', '5']:
        print("Invalid choice. Please try again.\n")
        continue

    item_list = [h, i, j, k, l]
    item = item_list[int(choice) - 1]
    price = menu[item]

    try:
        quantity = int(input(f"Enter quantity of {item}: "))
        if quantity <= 0:
            print("Quantity must be positive.\n")
            continue
    except ValueError:
        print("Invalid quantity. Please enter a number.\n")
        continue

    item_total = quantity * price
    total += item_total

    # Add to order summary
    if item in order_summary:
        order_summary[item]['quantity'] += quantity
        order_summary[item]['total'] += item_total
    else:
        order_summary[item] = {'quantity': quantity, 'total': item_total}

    print(f"{item} x {quantity} = ₹{item_total}\n")

# Final Bill Summary
print("========= Order Summary =========")
for item, details in order_summary.items():
    print(f"{item:<10} x {details['quantity']} = ₹{details['total']}")
print("=================================")
print(f"Total Bill: ₹{total}")
print("Thank you for ordering at Twinkle Food Place!")