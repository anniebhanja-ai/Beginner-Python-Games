#ROLL THE DICE GAME

import random

max_rolls = int(input("How many times would you like to roll the dice?: "))
total_rolls_tracked = 0

while True:
    question = input("Roll the dice? (y/n): ")
    if question.lower() == "y":
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f"You rolled a {die1} and a {die2}")

        total_rolls_tracked += 1
        print(f"Rolls so far: {total_rolls_tracked}")

     
        if total_rolls_tracked >= max_rolls:
            print("You have reached your maximum rolls!")
            break
    elif question.lower() == "n":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")
