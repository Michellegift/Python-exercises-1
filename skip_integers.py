# skip numbers divisible by 3 from 1 to 10
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print("Number:", i)
else:
    print("Skipped numbers divisible by 3")