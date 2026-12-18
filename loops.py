# Activity 1
for i in range(1, 10+1):
    print(f"23 x {i} = {23 * i}")

# Activity 2

row = int(input("Enter number of rows: "))
for i in range(1, row+1):
    for  j in range(i):
        print("*", end=" ")
    print()

# Activity 3

sum = 0 
num = 1 

while num <= 10:
    sum += num
    num += 1

print(f"The sum of the first 10 natural numbers is: {sum}")

# Activity 4

num = int(input("Enter number: "))
is_prime = False
if num > 1 :
    for i in range(2,num):
        if num % i == 0:
            is_prime = False
            break
        else:
            is_prime = True
else:
    is_prime = False

if is_prime == False:
    print(f"{num} is not a prime number")
else:
    print(f"{num} is a prime number")
