# create bytes from integers
byte_array = bytes([65, 66, 67]) # ASCII values for 'A', 'B', 'C'
if byte_array == b"ABC":
    print("Byte array created:", byte_array)
else:
    print("Bytes creation failed.")