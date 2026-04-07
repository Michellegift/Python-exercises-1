# divide complex numbers
a = 7 + 3j
b = 2 + 1j
result = a / b
if result.imag > 0:
    print("Division result:", result)
else:
    print("imaginary part non-positive.")
