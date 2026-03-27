import random

def prs_game():
    print("Welcome to Paper Rock Scissors!\n")
    player_choice = input(str("Please enter a numerical choice below.\n 1. Paper \n 2. Rock\n 3. Scissors\n "))
    game = {
        "1": "Paper",
        "2": "Rock",
        "3": "Scissors"
    }
    #computer = random.choice(list(game.keys()))
    computer = random.choice([game_value for game_value in game.values()])
    


    if player_choice == "1":
        value = "Paper"
    elif player_choice == "2":
        value = "Rock"
    elif player_choice == "3":
        value = "Scissors"
    else:
        print("This is not a valid entry. Please select 1, 2, or 3.")
        prs_game()
    
    

    if value == "Paper" and computer == "Rock":
        print("You chose PAPER and the computer selected ROCK.")
        print("Paper covers rock. You WIN!")
    elif value == "Rock" and computer == "Scissors":
        print("You selected ROCK and the computer selected SCISSORS.")
        print("Rock crushes Scissors. You WIN!")
    elif value == "Scissors" and computer == "Paper":
        print("You selected Scissors and the computer selected PAPER")
        print("Scissors cuts paper. You WIN!")
    elif value == computer:
        print(f"You both selected {value.upper()}. Please try again.")
    else:
        print(f"You selected {value.upper()} and the computer selected {computer.upper()} ")
        print(f"{computer.upper()} beats {value.upper()}. You LOSE!")

    while True:
        restart = input("\n Would you like to play again? (yes/no): ").strip().lower()
        if restart in ("yes", "y"):
            prs_game()
            break
        elif restart in ("no", "n"):
            print("Come back again!")
            break
        else:
            print("Please type 'yes' or 'no'.")

prs_game()