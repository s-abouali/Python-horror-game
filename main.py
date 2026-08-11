import time
import random

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def pause():
    time.sleep(1)

def game_over(message):
    slow_print("\n" + message)
    slow_print("\nGAME OVER.")
    exit()

def main():
    slow_print("===================================")
    slow_print("       THE HOUSE ON BLACK ROAD")
    slow_print("===================================")
    pause()

    name = input("\nWhat is your name? ")
    slow_print(f"\nWelcome, {name}...")

    pause()
    slow_print("\nIt is 2:13 AM.")
    slow_print("You are driving home when your car suddenly stops.")
    slow_print("There is no signal.")
    slow_print("No other cars are on the road.")
    slow_print("\nThen you notice a house in the distance.")

    choice = input("\nDo you enter the house? (yes/no): ").lower()

    if choice == "no":
        slow_print("\nYou decide to stay in your car.")
        pause()
        slow_print("Five minutes pass...")
        slow_print("Then someone knocks on your window.")

        choice = input("\nDo you look? (yes/no): ").lower()

        if choice == "yes":
            game_over("You slowly turn your head...")
            slow_print("A pale face is staring directly at you.")
        else:
            slow_print("\nYou keep your eyes forward.")
            slow_print("The knocking stops.")
            slow_print("You start the car again.")
            slow_print("\nYou drive away.")
            slow_print("You survived... this time.")
            return

    elif choice != "yes":
        slow_print("\nYou hesitate.")
        slow_print("The house seems to get closer.")
        game_over("You hear a whisper from the back seat.")

    slow_print("\nYou walk toward the house.")
    pause()

    slow_print("\nThe front door is already open.")
    slow_print("Inside, there is a hallway with three doors.")

    slow_print("\n1. A bedroom")
    slow_print("2. A basement")
    slow_print("3. A bathroom")

    choice = input("\nWhich door do you enter? ")

    if choice == "1":
        slow_print("\nYou enter the bedroom.")
        slow_print("There is an old mirror on the wall.")
        slow_print("You look into it...")
        pause()

        slow_print("\nYour reflection isn't moving.")

        choice = input("\nDo you touch the mirror? (yes/no): ").lower()

        if choice == "yes":
            game_over("Your reflection grabs your hand from the other side.")
        else:
            slow_print("\nYou run out of the room.")
            slow_print("But the hallway is different now.")

    elif choice == "2":
        slow_print("\nYou open the basement door.")
        slow_print("Cold air rushes past you.")
        slow_print("You hear someone quietly breathing below.")

        choice = input("\nGo downstairs? (yes/no): ").lower()

        if choice == "yes":
            slow_print("\nYou slowly walk down the stairs.")
            slow_print("Step...")
            slow_print("Step...")
            slow_print("Step...")

            pause()

            slow_print("\nA voice whispers:")
            slow_print(f'"{name}..."')

            game_over("You realize the voice knows your name.")
        else:
            slow_print("\nYou close the basement door.")
            slow_print("Something scratches the other side.")

    elif choice == "3":
        slow_print("\nYou enter the bathroom.")
        slow_print("The light flickers.")
        slow_print("There is a message written on the mirror:")

        slow_print('\n"DO NOT LOOK BEHIND YOU."')

        choice = input("\nDo you turn around? (yes/no): ").lower()

        if choice == "yes":
            game_over("There is nothing there.")
            slow_print("You look back at the mirror...")
            slow_print("Your reflection is smiling.")
        else:
            slow_print("\nYou refuse to turn around.")
            pause()
            slow_print("A voice whispers directly into your ear:")
            slow_print('"Good choice."')

    else:
        slow_print("\nYou stand in the hallway.")
        pause()
        slow_print("The three doors slowly close.")
        game_over("Something grabs your shoulder.")

    slow_print("\n\nYou run toward the front door.")
    pause()
    slow_print("You escape the house.")
    slow_print("\nBut when you look back...")
    slow_print("There is no house.")
    slow_print("Only an empty field.")

    slow_print("\nYou check your phone.")
    slow_print("The time is 2:13 AM.")

    slow_print("\nYou realize...")
    slow_print("You never left.")

    slow_print("\nTHE END.")


if __name__ == "__main__":
    main()
