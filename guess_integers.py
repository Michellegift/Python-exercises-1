# guess the secret number game
secret_number = 7
guess = 0
while guess != secret_number:
    guess += 1 
# trying numbers 1,2,3...
    print("Guessing:", guess)
else:
    print("Correct! The secret number is", secret_number) 
