# deduct amounts until balance is too low
balance = 100.0
withdrawal = 15.5
while balance > 20.0:
    print("Balance before withdrawal:", balance)
    balance -=withdrawal
else:
    print("Low balance warning. Final balance:", balance)
    