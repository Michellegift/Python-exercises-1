# atm withdrawal simulation
balance = 50
withdraw = 10
while balance >=withdraw:
    print("Withdrawing" , withdraw)
    balance -= withdraw
else:
    print("No more funds. Remaining balance:" , balance)