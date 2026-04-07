# Fing the largest number in a list
numbers = [5,9,2,10,3]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
else:
    print(f"The largest number is: {largest}")