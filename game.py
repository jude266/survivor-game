
import random

while True:

    health = 100
    inventory = []
    score = 0

    print("\n========================")
    print("     SURVIVAL ISLAND")
    print("========================")

    name = input("Enter your name: ")

    print("\nWelcome", name)
    print("You wake up on a beach after a plane crash.")
    print("You need to find a way home.")

    print("\n1. Explore the forest")
    print("2. Stay on the beach")

    choice = input("Choose: ")

    if choice == "1":
        print("\nYou walk into the forest.")
        print("You hear something moving in the bushes.")
        print("1. Investigate")
        print("2. Run away")

        choice = input("Choose: ")

        if choice == "1":
            if random.randint(1, 2) == 1:
                print("You found some food!")
                inventory.append("Food")
                score += 10
            else:
                print("A wild animal attacks you!")
                health -= 50

        else:
            print("You safely escape.")

    elif choice == "2":
        print("\nYou search the beach.")
        print("1. Search the wreckage")
        print("2. Look for water")

        choice = input("Choose: ")

        if choice == "1":
            print("You find a backpack.")
            inventory.append("Backpack")
            score += 10
        else:
            print("You find a bottle of water.")
            inventory.append("Water")

    if health > 0:
        print("\nYou see a cave nearby.")
        print("1. Enter the cave")
        print("2. Walk past it")

        choice = input("Choose: ")

        if choice == "1":
            print("\nThe cave is very dark.")
            print("1. Keep walking")
            print("2. Turn back")

            choice = input("Choose: ")

            if choice == "1":
                if random.randint(1, 2) == 1:
                    print("You found a treasure chest!")
                    inventory.append("Key")
                    score += 30
                else:
                    print("You fall and get injured.")
                    health = 0
            else:
                print("You leave the cave safely.")

        else:
            print("You continue exploring.")

    if health > 0:
        print("\nYou reach a hill overlooking the island.")
        print("You can see a boat in the distance.")
        print("1. Try to reach the boat")
        print("2. Return to the beach")

        choice = input("Choose: ")

        if choice == "1":
            if "Key" in inventory:
                print("\nYou use the key to start the boat!")
                print("You escaped the island!")
                score += 100
            else:
                print("\nThe boat is locked.")
                print("You cannot escape yet.")

        else:
            print("You return to the beach.")

    if health <= 0:
        print("\nYou didn't survive the island.")
        print("GAME OVER")

    print("\n========================")
    print("       GAME RESULTS")
    print("========================")
    print("Player:", name)
    print("Health:", health)
    print("Inventory:", inventory)
    print("Final score:", score)

    again = input("\nWould you like to play again? (yes/no): ")

    if again.lower() != "yes":
        print("\nThanks for playing!")
        break
