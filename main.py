import random

# generate correct number using randint from random library
correct_number = random.randint(1, 100)

# collect the guess function
def collect_guess(guess):
  # check if the guess is an integer
  try:
    # convert guess into integer
    guess = int(guess)
    # return guess
    return guess
  # if it is not
  except ValueError:
    # print error
    print('Game Master: That is not a number')
    # return false
    return False

# compare numbers function
def compare_numbers(guess):
  # number comparison
  if user_number != correct_number:
    # number is too high case
    if user_number > correct_number:
      print(f"Game Master: That number is too high\n")
    # number is too low case
    else:
      print(f"Game Master: That number is too low\n")
  # number is correct
  else:
    # you win statement
    print(f"Game Master: Congrats! {correct_number} is the correct number!")
    # return true
    return True

# loop indefinitely
while True:
  # collect the guess
  user_number = collect_guess(input("Game Master: Guess a number between 1 and 100\n\n"))
  # new line after user input
  print()
  # if number is truthy
  if user_number:
    # compare the numbers, if it returns true, user won
    if compare_numbers(user_number):
      # break out of loop
      break