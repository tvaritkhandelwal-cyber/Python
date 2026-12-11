# My Snack Shop
# Step 2
snack_name = "Chips"
price = 1.5
quantity = 10
is_available = True

print("Snack:", snack_name)
print("Price:", price)
print("Quantity:", quantity)
print("Is it available:", is_available)

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_available))

# Step 3
print("Total Sale Value:", price * quantity)
print("Sale Price:", price - 0.5)
print("Double Stock:", quantity * 2)

# Step 4
print("Price Less than 2:", price < 2)
print("Quantity Greater than 5:", quantity > 5)
print("Price $1.5:",price == 1.5)

# Step 5
print("Shop Name:", "Quick" + " " + "Bites")
print("Letters in Name:",len(snack_name))
print("First Letter:", snack_name[0])

# Step 6 
price_a = 1.5
price_b = 3.0

print("Before Swap:",price_a , "and" , price_b )

temp = price_a
price_a = price_b
price_b = temp 

print("After Swap:",price_a , "and" , price_b )