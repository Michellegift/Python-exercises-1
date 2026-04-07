# remove spaces from bytes
data = b" Hello World"
result = b""
i = 0
while i < len(data):
    if data[i] != 32:  # ASCII value for space
        result += bytes([data[i]])
    i += 1
else:
    print(result) 