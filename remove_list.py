# remove all items from the list
numbers = [1, 2, 3]
while numbers:
    removed = numbers.pop()
    print("removed", removed)
else:
    print("All items removed. List is now empty:", numbers)