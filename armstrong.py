strinput = input("Enter a Number: ")
digitCount = len(strinput)
print(f"Number of Digits: {digitCount}")

total = 0
for i in range(digitCount):
    power = int(strinput[i]) ** digitCount
    print(f"{strinput[i]} ^ {i+1} = {power}")
    total += power
    
print("Sum =",total)
if total == int(strinput):
    print("Number is Armstrong Number")
else:
    print("Number is not a Armstrong Number")