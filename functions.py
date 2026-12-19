# Activity 1

def intro(name):
    print("Good Evening, My name is",name)

name = input("Enter Name: ")
intro(name)

# Activity 2

def factorial(n,fact):
    fact = fact * n
    if n != 1:
        factorial(n - 1,fact) 
    else:
        print(f"Factorial of {num} is {fact}")

num = int(input("Enter Number: "))
factorial(num,1)

# Activity 3

def add(a,b):
    return a + b

def sub(a,b):
    return a - b 

def mult(a,b):
    return a * b

def div(a,b):
    return a / b 

num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
sum = add(num1, num2)
diff = sub(num1, num2)
prod = mult(num1, num2)
quot = div(num1, num2)
print(f"Sum of {num1} and {num2} is {sum}")
print(f"Difference of {num1} and {num2} is {diff}")
print(f"Product of {num1} and {num2} is {prod}")
print(f"Quotient of {num1} and {num2} is {quot}")