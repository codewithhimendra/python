# Text-Based Adventure Game

# Player starts in the entrance room
def start():
    print("You are standing in the entrance of a mysterious cave.")
    print("You see paths leading to the north and east.")
    choice = input("Which way do you want to go? (north/east): ").lower()

    if choice == "north":
        treasure_room()
    elif choice == "east":
        trap_room()
    else:
        print("Invalid choice. Try again.")
        start()

# Treasure Room
def treasure_room():
    print("\nYou've entered a room filled with glittering treasures.")
    print("But a dragon is guarding the treasure!")
    choice = input("Do you want to fight the dragon or flee? (fight/flee): ").lower()

    if choice == "fight":
        fight_dragon()
    elif choice == "flee":
        print("You run back to the entrance.")
        start()
    else:
        print("Invalid choice. Try again.")
        treasure_room()

# Dragon Fight
def fight_dragon():
    print("\nYou engage in a fierce battle with the dragon!")
    print("It's a tough fight, but you have a chance to win.")
    choice = input("Do you want to use a sword or cast a spell? (sword/spell): ").lower()

    if choice == "sword":
        print("You swing your sword and defeat the dragon!")
        print("You collect the treasure and become a hero!")
        print("Congratulations! You win!")
    elif choice == "spell":
        print("You cast a spell, but the dragon is immune to magic.")
        print("The dragon breathes fire, and you perish in the flames.")
        print("Game Over!")
    else:
        print("Invalid choice. Try again.")
        fight_dragon()

# Trap Room
def trap_room():
    print("\nYou step into a room with suspicious tiles on the floor.")
    print("Suddenly, you hear a click. It's a trap!")
    choice = input("Do you want to jump over the trap or disarm it? (jump/disarm): ").lower()

    if choice == "jump":
        print("You successfully jump over the trap and escape!")
        print("You find a hidden path leading back to the entrance.")
        start()
    elif choice == "disarm":
        print("You try to disarm the trap, but it triggers and you're caught in a deadly spike trap.")
        print("Game Over!")
    else:
        print("Invalid choice. Try again.")
        trap_room()

# Start the game
start()
