# filter even numbers from a list
nums = [1, 2, 3, 4, 5, 6]
even_nums = []
for n in nums:
    if n % 2 == 0:
        even_nums.append(n)
else:
    print("Even numbers are:", even_nums)