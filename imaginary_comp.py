# compare real and imaginary parts of a complex number
values = [2+3j, 4+2j, 1+5j]
for v in values:
    if v.imag > v.real:
        print(v, "Imaginary part is greater.")
    elif v.imag == v.real:
        print(v, "real and imaginary parts are equal.")
    else:
        print(v, "Real part is greater.")
else:
    print("Comparison complete.")