#jasmin
#rock paper scissors

import random

def rps():
    player = 0
    computer = 0
    tie = 0
    while True:
        choice = input("rock, paper, or scissors: ")
        comp = random.randint(1, 3)
        if comp == 1 and choice == "rock":
            print("computer plays: rock")
            print("tie!")
            tie = tie + 1
        elif comp == 1 and choice == "paper":
            print("computer plays: rock")
            print("won!")
            player = player + 1
        elif comp == 1 and choice == "scissors":
            print("computer plays: rock")
            print("lost!")
            computer = computer + 1

        elif comp == 2 and choice == "rock":
            print("computer plays: paper")
            print("lost!")
            computer = computer + 1
        elif comp == 2 and choice == "paper":
            print("computer plays: paper")
            print("tie!")
            tie = tie + 1
        elif comp == 2 and choice == "scissors":
            print("computer plays: paper")
            print("won!")
            player = player + 1

        elif comp == 3 and choice == "rock":
            print("computer plays: scissors")
            print("won!")
            player = player + 1
        elif comp == 3 and choice == "paper":
            print("computer plays: scissors")
            print("lost!")
            computer = computer + 1
        elif comp == 3 and choice == "scissors":
            print("computer plays: scissors")
            print("tie!")
            tie = tie + 1

        else:
            print("Sorry, your answer can not be read. Please try again.")

        print("player: ", player)
        print("computer: ", computer)
        print("tie: ", tie)




rps()
