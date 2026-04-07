# count vowels in a string
text = "Hello World"
vowels = "aeiou"
count = 0
for char in text:
    if char in vowels:
        count += 1
else:
    print("Number of vowels:", count)