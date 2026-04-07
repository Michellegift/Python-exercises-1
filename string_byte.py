# convert string to bytes
text = "Hello"
byte_data = text.encode('utf-8')
if isinstance(byte_data, bytes):
    print("Byte data:", byte_data)
else:
    print("Conversion failed.")