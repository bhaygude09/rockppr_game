import random

# Options
choices = ["rock", "paper", "scissors"]

while True:
    # User input
    user = input("Enter rock, paper or scissors (or 'quit' to stop): ").lower()
    if user == "quit":
        print("Thanks for playing!")
        break
    if user not in choices:
        print("Invalid choice, try again.")
        continue

    # Computer choice
    computer = random.choice(choices)
    print(f"Computer chose: {computer}")

    # Decide winner
    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")