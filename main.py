'''
rock paper scissors game
'''
import random

computer_choice = random.choice([1, -1, 0])
input_choice = input("Enter your choice : ")
dict = {'r': 1, 'p': -1, 's': 0}
reversedict = { 1: 'rock', -1: 'paper', 0: 'scissors' }

you = dict[input_choice]

print(f"You chose {reversedict[you]} and computer chose {reversedict[computer_choice]}")

if (computer_choice == you):
    print("It's a tie")

else:
        if (computer_choice == -1 and you == 1 ):
            print ("you lose")
        elif (computer_choice == 1 and you == 0):
            print ("you lose")
        elif (computer_choice == 0 and you == -1):
            print ("you lose")
        elif (computer_choice == 1 and you == -1):
            print ("you win")
        elif (computer_choice == -1 and you == 0):
            print ("you win")
        elif (computer_choice == 0 and you == 1):
            print ("you win")    
        else:
            print ("something went wrong ")