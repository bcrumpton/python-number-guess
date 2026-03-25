import random

# generate correct number using randint from random library
correct_number = random.randint(1, 100)

# collect the guess function
def collect_guess():
  # loop until you get a valid integer
  while True:
    # collect and convert integer
    try:
      return int(input("Game Master: Guess a number between 1 and 100\n\n"))
    # if conversion fails, let em know
    except ValueError:
      print('Game Master: That is not a number')

# compare numbers function
def compare_numbers(guess):
  # number is too high case
  if guess > correct_number:
    print(f"Game Master: That number is too high\n")
  # number is too low case
  elif guess < correct_number:
    print(f"Game Master: That number is too low\n")
  # number is correct
  else:
    # you win statement
    print(f"Game Master: Congrats! {correct_number} is the correct number!")
    return True

# loop indefinitely
while True:
  # collect the guess
  user_number = collect_guess()
  # new line after user input
  print()
  # compare the numbers, if it returns true, user won
  if compare_numbers(user_number):
    # break out of loop
    break