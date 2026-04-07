# check for duplicate items in a list
numbers = [1,3,5,3,7]
seen = []
for n in numbers:
    if n in seen:
        print("duplicate found:", n)
    else:
        seen.append(n)
else:
    print("No duplicates found.")