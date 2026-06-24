import random

options=("rock", "paper", "scissor")
playing=True

while playing:
    player=None
    computer= random.choice(options)

    while player not in options:
        player = input("enter choice (Rock/Paper/Scissor):")

    print(f"player: {player}")
    print(f"computer: {computer}")

    if player == computer:
        print("it's a tie !")
    elif player == "rock" and computer == "scissor":
        print("player win!")
    elif player == "scissor" and computer == "paper":
        print("player win!")
    elif player=="paper" and computer=="rock":
        print("player win!")
    else:
        print("computer win!")


    playAgain=input("want to play again (y/n):").lower()

    if playAgain =="n":
        print("Game Ended")
        break
