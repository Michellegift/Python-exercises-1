# calculate modulus (magnitude)
z = 3 + 4j
magnitude = (z.real**2 + z.imag**2)**0.5
if magnitude == 5:
    print("Magnitude:" , magnitude)
else:
    print("Different magnitude")