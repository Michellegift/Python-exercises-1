# convert bytes back to string
b = b"hello"
decoded = b.decode('utf-8')
if decoded == "hello":
    print("Decoded string:", decoded)
else:
    print("Decoding failed.")