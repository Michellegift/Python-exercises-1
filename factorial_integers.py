# calculate factorial of 5
number = 5
result = 1
while number > 0:
    result *= number
    number -= 1
else:
    print("Factorial is", result)