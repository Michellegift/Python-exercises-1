# find the largest number in a list
numbers = [10, 42, 5, 8]
max_num = numbers[0]
for n in numbers:
    if n > max_num:
        max_num = n
else:
    print("The largest number is:", max_num)