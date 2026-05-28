
# Ask the user for pizza size
size = input("Enter pizza size (small or large): ")

# Ask for number of toppings
toppings = int(input("Enter number of toppings: "))

# Ask for delivery distance
distance = int(input("Enter delivery distance in miles: "))

# Determine base pizza cost
if size == "small":
    base_cost = 8
elif size == "large":
    base_cost = 12
else:
    print("Invalid pizza size.")
    exit()

# Calculate toppings cost
toppings_cost = toppings * 1

# Calculate delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5)

# Calculate total cost
total_cost = base_cost + toppings_cost + delivery_fee

# Display the result
print(f"Total order cost: ${total_cost}")