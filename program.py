import random

#Give the random list
shoot = {1: "Paper", 2: "Rock", 3: "Scissors"}
#make choices for numerical input later
choice_1 = "Paper"
choice_2 = "Rock"
choice_3 = "Scissors"
#make random shot based on earlier list
computer_shot = random.choice(shoot)

#Welcome player to game
print("Welcome to Paper, Rock, Scissors! ")
 
#Choose 1, 2, 3
    #make sure number is an int between 1-3

choice = int(input("Please select 1 - Paper, 2 - Rock, or 3 - Scissors: ")) 

#rename into something both can use numerically
    #catch any numbers that are not 1-3
if choice not in shoot :
    print("This is a not a valid entry. Please select 1, 2 or 3.")
elif choice == 1:
    choice = choice_1
elif choice == 2:
    choice = choice_2
else:
    choice = choice_3

#Have players choice go against random shoot

if choice == choice_1 and computer_shot == "Rock":
    print("Paper covers rock. YOU WIN!")
elif choice == choice_2 and computer_shot == "Scissors":
    print("Rock crushes scissors. YOU WIN!")
elif choice == choice_3 and computer_shot == "Paper":
    print("Scissors cut paper. YOU WIN!")
elif choice == computer_shot:
    print("Both selected ", choice,". TRY AGAIN")
else:
    print(choice, "loses to ", computer_shot)



#ask if player would like to play again
    #if yes loop back to begining if no break
