# ROCK PAPER SCISSORS

import random

game_map = {
    "r": "Rock",
    "p": "Paper",
    "s": "Scissors"
}

options = ("Rock", "Paper", "Scissors")

while True:
    user_choice = input("Rock, paper or scissors? (r/p/s): ").strip().lower()
    if user_choice in game_map:
        user_choice = game_map[user_choice]
        computer_choice = random.choice(options)
        print(f"You chose {user_choice}")
        print(f"Computer chose {computer_choice}")
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
             (user_choice == "Paper" and computer_choice == "Rock") or \
             (user_choice == "Scissors" and computer_choice == "Paper"):
            print("You win!")
        else:
            print("Computer wins!")
        should_continue = input("Continue playing? (y/n): ").lower()
        if should_continue == "n":
            break
    else:
        print("Invalid choice!")
