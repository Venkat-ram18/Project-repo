import random 

print('Hello Welcome to game, rock, paper and scissors')

user = input("enter a choice : ").lower()

choices = ['rock', 'paper', 'scissors']

computer = random.choice(choices)

print('computer: ', computer)

# Tie case:
if user == computer:
    print('Game is tie')


# your winning case:

elif user == 'rock' and computer == 'sciccors':
    print('You win')

elif user == 'paper' and computer == 'rock':
    print('you win')

elif user == 'scissors' and computer == 'paper':
    print('You win')


# Computer winning case:

elif computer == 'paper' and user == 'rock':
    print('Computer win')

elif computer == 'rock' and user == 'scissors':
    print('Computer win')
  
elif computer == 'scissors' and user == 'paper':
    print('computer win')

