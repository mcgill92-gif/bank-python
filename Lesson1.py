name = input('Please enter your name:')
age = int(input('Please enter your age:'))

if age >= 18:
    print(f'{name.title()}, you are of legal age.')
else:
    print(f'{name.title}, you are not of legal age.')