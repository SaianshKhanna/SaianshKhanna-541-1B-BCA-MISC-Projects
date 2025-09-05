import random

def r_p_s():
    print("Welcome to Rock, Paper, Scissors!")

    choices = ("rock","paper","scissors")
    pl_choice = input("Please enter your choice [Rock, Paper, Scissors]:")
    pl_choice = pl_choice.lower()

    if pl_choice not in choices:
        print("Invalid Choice, Please try again.")
        r_p_s()

    com_choice = random.choice(choices)
    print(f"The computer chose {com_choice}.")

    if pl_choice == com_choice:
        print("It's a TIE!!")
        Cont = input("Do you wish to play again [Yes, No]?")
        Cont = Cont.lower()
        if Cont == "yes":
            return
        else:
            print("Thank You for Trying out the Game.")
    elif (pl_choice == "rock" and com_choice == "scissors") or (pl_choice == "scissors" and com_choice == "paper") or (pl_choice == "paper" and com_choice == "rock"):
        print("You win!!")
        Cont = input("Do you wish to play again [Yes, No]?")
        Cont = Cont.lower()
        if Cont == "yes":
            return
        else:
            print("Thank You for Trying out the Game.")
    else:
        print("Computer won!!")
        Cont = input("Do you wish to play again [Yes, No]?")
        Cont = Cont.lower()
        if Cont == "yes":
            return
        else:
            print("Thank You for Trying out the Game.")
r_p_s()
