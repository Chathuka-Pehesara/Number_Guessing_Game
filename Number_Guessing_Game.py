"""
========================================================================================================
                    ........Welcome to the Number Guessing Game and Enjoy........
========================================================================================================
"""

import numpy as np

def quiz_type():
 print(
"""Instructions:You can choose s for Easy, m for Moderate, l for Hard game.
    # The easy game have 10  numbers 1 to 10.
    # The moderate game have 50  numbers 1 to 50.
    # The hard game have 100 numbers 1 to 100.""")
 type = input("What kind of game do you need? :")

 if type == "s":
  hide_num = np.random.randint(1, 10)
 elif type == "m":
  hide_num = np.random.randint(1, 50)
 elif type == "l":
  hide_num = np.random.randint(1, 100)
 else:
  print("Please enter valid input...!")
 return hide_num


def hint(number, b):
 choice = input("Do you want a hint? (y for Yes and n for No) :")

 if choice == "y":
  if number < b:
   print("Your guess answer is lower than to the number.")
  else:
   print("Your guess answer is greater than to the number.")


def game(target):
 
 attempt = 1

 while(True):
  number = int(input("Enter a guessing number :"))

  if number < target:
   print("You are so close.try again..")

  elif number > target:
   print("You are so close.try again..")
  
  elif number == target:
   print("Congratulations!! you guess the correct number.")
   break
  else:
   print("please enter valid input..")
 
  attempt += 1
  if attempt % 2 == 0:
   hint(number, target)

 return attempt

## The main program
print()
print("               ........Welcome to the Number Guessing Game and Enjoy........                   ")
c_type = quiz_type()
total_attempts = game(c_type)

print("You got ",total_attempts, " attempts to guess the answer.")

