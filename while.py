print('BANK OF BCI')
coba = 0
pin = int(input('Enter your PIN: '))
while pin != 1234 and coba < 2:
    pin = int(input('WRONG PIN! Enter your PIN again: '))
    coba += 1
if pin == 1234:
    print('PIN accepted!')
else:
    print('Your card is blocked!')
