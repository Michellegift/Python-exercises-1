# multiply complex numbers
num1 = 3 + 4j
num2 = 2 + 5j
product = num1 * num2
if product.real < 0:
    print("Product:", product)
else:
    print("Real part is non-negative.")