"""
Functions: a guessing game built from several small functions.

The computer envisions a number, and the player tries to reveal it
in a limited number of guesses.

    python 09_guessing.py
"""

import random

lower_limit = 1
upper_limit = 100
max_guesses = 7


def start_game_message(ll: int, ul: int, mg: int) -> str:
    return f"I envisioned a number between {ll} and {ul}.\nTry to reveal it in {mg} guesses."


def hint(guess: int, envisioned: int) -> str:
    return "Too small." if guess < envisioned else "Too big."


def win_message(ng: int, gsf: int) -> str:
    return f"CONGRATULATIONS! YOU WIN! Number {ng} is the envisioned one!\nYou revealed it in {gsf} guesses."


def lose_message(en: int) -> str:
    return f"SORRY! YOU LOSE! Number is {en}!"


envisioned_number = random.randint(lower_limit, upper_limit)
print(start_game_message(lower_limit, upper_limit, max_guesses))

user_won = False
guesses_so_far = 0
while guesses_so_far < max_guesses and not user_won:
    new_guess = int(input("Your guess: "))
    guesses_so_far += 1
    if new_guess == envisioned_number:
        user_won = True
    else:
        print(hint(new_guess, envisioned_number))

if user_won:
    print(win_message(new_guess, guesses_so_far))
else:
    print(lose_message(envisioned_number))
