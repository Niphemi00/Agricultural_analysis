from random import randint as rd

def guess_number():
  attempts = 0
  playing = True
  guess_range  = int(input("what's your guess range: "))
  print(f"I just thought of a number between 0 and {guess_range}. Try to guess it!")
  random_number = rd(0, guess_range)
  while playing:
    user_input = int(input(f"Guess a number between 0 and {guess_range}: "))
    attempts += 1
    if user_input == random_number:
      print(f"Correct! You guessed it in {attempts} attempts.")
      playing = False
    elif user_input > random_number:
      print("User's value is higher!, Try again....")
    else:
      print("User's value is lower, Try again....")

guess_number()