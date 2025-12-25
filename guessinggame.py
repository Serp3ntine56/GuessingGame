import random
number = random.randint(1,20)
win = False
while win == False:
    answer=int(input('Enter a number from 1-20: '))
    if answer == number:
        win = True
        print('You win!')
    elif answer > number:
        print('Too high!')
    elif answer < number:
        print('Too low!')
