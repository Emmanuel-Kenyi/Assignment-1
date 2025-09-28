# Question 2
num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

# Compare numbers
if num1 > num2:
    print(f"{num1} is greater than {num2}")
elif num2 > num1:
    print(f"{num2} is greater than {num1}")
else:
    print("Both numbers are equal")

# Check even/odd condition
if num1 % 2 == 0 and num2 % 2 == 0:
    print("Both are even")
else:
    print("At least one is odd")
