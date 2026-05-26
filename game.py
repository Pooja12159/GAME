#  Easy Rock Paper Scissors Game

# import random

# items = ["rock", "paper", "scissors"]

# computer = random.choice(items)

# player = input("Choose rock, paper, or scissors: ")

# print("Computer chose:", computer)

# if player == computer:
#     print("Tie!")

# elif player == "rock" and computer == "scissors":
#     print("You Win!")

# elif player == "paper" and computer == "rock":
#     print("You Win!")

# elif player == "scissors" and computer == "paper":
#     print("You Win!")

# else:
#     print("Computer Wins!")

import random

# score variables
player_score = 0
computer_score = 0

# function to play game
def play_game():
    global player_score, computer_score

    items = ["rock", "paper", "scissors"]

    computer = random.choice(items)

    player = input("Choose rock, paper, or scissors: ").lower()

    print("Computer chose:", computer)

    if player == computer:
        print("Tie!")

    elif player == "rock" and computer == "scissors":
        print("You Win!")
        player_score += 1

    elif player == "paper" and computer == "rock":
        print("You Win!")
        player_score += 1

    elif player == "scissors" and computer == "paper":
        print("You Win!")
        player_score += 1

    elif player not in items:
        print("Invalid Input")

    else:
        print("Computer Wins!")
        computer_score += 1

    print("Player Score:", player_score)
    print("Computer Score:", computer_score)


# game loop
while True:
    play_game()

    again = input("Play again? (yes/no): ").lower()

    if again != "yes":
        print("Final Score")
        print("Player:", player_score)
        print("Computer:", computer_score)
        print("Game Over")
        break
