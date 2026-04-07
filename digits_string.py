# check if a string contrains digits
data = "abc123"
for char in data:
    if char.isdigit():
        print("contains digits.")
        break
else:
    print("No digits found.")