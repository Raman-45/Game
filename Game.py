import random
import time
from colorama import Fore, Style

# Display game rules
print(Fore.BLUE + "Welcome to Rock-Paper-Scissors!\n" + Style.RESET_ALL)
print(Fore.BLUE + "Winning Rules:" + Style.RESET_ALL)
print(Fore.BLUE + "Rock vs Paper -> Paper wins" + Style.RESET_ALL)
print(Fore.BLUE + "Rock vs Scissors -> Rock wins" + Style.RESET_ALL)
print(Fore.BLUE + "Paper vs Scissors -> Scissors wins" + Style.RESET_ALL)

choices = ["Rock", "Paper", "Scissors"]

while True:

    print(Fore.BLUE + "Choose an option:" + Style.RESET_ALL)
    print(Fore.YELLOW + "1 - Rock" + Style.RESET_ALL)
    print(Fore.YELLOW + "2 - Paper" + Style.RESET_ALL)
    print(Fore.YELLOW + "3 - Scissors" + Style.RESET_ALL)

    # Validate user input
    try:
        choice = int(input(Fore.CYAN + "Enter your choice: " + Style.RESET_ALL))
    except ValueError:
        print(Fore.RED + "Please enter a valid number.\n" + Style.RESET_ALL)
        continue

    while choice < 1 or choice > 3:
        choice = int(input(Fore.CYAN + "Please enter a valid choice (1-3): " + Style.RESET_ALL))

    # User choice
    user_choice = choices[choice - 1]

    print(Fore.GREEN + "\nUser choice is:", user_choice + Style.RESET_ALL)
    print(Fore.YELLOW + "Now it's Computer's Turn..." + Style.RESET_ALL)
    time.sleep(2)  # Simulate thinking time

    # Computer choice
    comp_choice = random.randint(1, 3)
    computer_choice = choices[comp_choice - 1]

    print(Fore.LIGHTBLUE_EX + "Computer choice is:", computer_choice + Style.RESET_ALL)
    print(user_choice, "vs", computer_choice)

    # Determine winner
    if choice == comp_choice:
        print(Fore.LIGHTYELLOW_EX + "<== It's a Tie! ==>" + Style.RESET_ALL)

    elif (
        (choice == 1 and comp_choice == 3) or
        (choice == 2 and comp_choice == 1) or
        (choice == 3 and comp_choice == 2)
    ):
        print(Fore.GREEN + "<== User Wins! ==>" + Style.RESET_ALL)

    else:
        print(Fore.LIGHTMAGENTA_EX + "<== Computer Wins! ==>" + Style.RESET_ALL)

    # Play again
    while True:
        ans = input("\nDo you want to play again? (Y/N): ").lower()

        if ans in ['y', 'n']:
            break

        print(Fore.RED + "Please enter Y or N." + Style.RESET_ALL)

    if ans == 'n':
        break

    print()

print(Fore.LIGHTBLUE_EX + "\nThanks for playing!" + Style.RESET_ALL)