balance = 3000
withdraw =float(input('How much would you like to withdraw:'))
if withdraw <= 0:
    print('Invalid option')
elif withdraw > balance:
    print('Insufficient balance')
else:
    balance -= withdraw
    print(balance)