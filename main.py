import random

# generate correct number using randint from random library
correct_number = random.randint(1, 100)

def collect_guess(guess):
  guess = int(guess)
  return guess
  
user_number = collect_guess(input("Guess a number between 1 and 100\n"))

print(f"User guessed {user_number}")

# loop while the user number isn't equal to the correct number
# while(user_number != correct_number):
#   if(user_number > correct_number):
#     print(f"{user_number} is too high")
#     user_number = int(input("Guess a number from 1 to 100\n"))
#   elif(user_number < correct_number):
#     print(f"{user_number} is too low")
#     user_number = int(input("Guess a number from 1 to 100\n"))

# if(isinstance(user_number, int)):
  
# print(f"Congrats! You've guessed the correct number!");