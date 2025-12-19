# # Structure for each point
# def previousDecision():
#     saveOutcome("Decided to go ...")
#     # Narrative
#     print("You find yourself in a dark, damp room with two doors...")
#     # Decision
#     choice = input("Do you want to go left or right? (left/right): ").lower()
#     # Choice/Outcome Handling
#     if choice == "left":
#         print("You chose to go left...")
#         nextDecision()
#     elif choice == "right":
#         print("You chose to go right...")
#         nextDecision()
#     else:
#         print("Invalid choice. Try again.")
#         previousDecision()

sword = False

# Adventure Start - Explore | Leave
def startAdventure():
    print("You awake in a mysterious fortress...")
    choice = input("Do you want to explore the fortress or leave through the door? (explore/leave): ").lower()
    if choice == "explore":
        print("You decide to explore the fortress...")
        exploreFortress()
    elif choice == "leave":
        print("You decide to leave the fortress...")
        leaveFortress()
    else:
        print("Invalid choice. Try again.")
        startAdventure()

# Explore Fortress - Sword | Man
def exploreFortress():
    saveOutcome("Explored the fortress...")
    # Narrative
    print("While exploring the fortress, you find yourself in a large chamber with two rooms...")
    print("One is an armory, surely containing a sword, and the other contains a weak man...")
    # Decision
    choice = input("Do you plunder the armory or speak to the man? (armory/man): ").lower()
    # Choice/Outcome Handling
    if choice == "armory":
        print("You chose to go to the armory...")
        armory()
    elif choice == "man":
        print("You chose to speak to the man...")
        talkToMan()
    else:
        print("Invalid choice. Try again.")
        exploreFortress()

# Armory - Stairs | Gate
def armory():
    saveOutcome("Decided to plunder the armory...")
    # Narrative
    print("You enter the armory and find a sword...")
    global sword
    sword = bool(input("Do you want to take the sword? (yes/no): ").lower() == "yes")
    print("There are two exits from the armory, a set of stairs and a gate...")
    # Decision
    choice = input("Do you take the stairs or push open the gate? (stairs/gate): ").lower()
    # Choice/Outcome Handling
    if choice == "stairs":
        print("You ascend the stairs...")
        stairs()
    elif choice == "gate":
        print("You push open the gate...")
        gate()
    else:
        print("Invalid choice. Try again.")
        armory()

# Talk to Man - Steal | Listen
def talkToMan():
    saveOutcome("Spoke to the man...")
    # Narrative
    print("The man is very weak and begins telling you about his long journey...")
    print("You notice that he is holding a small bag of gold...")
    # Decision
    choice = input("Do you steal the gold or listen to the man? (steal/listen): ").lower()
    # Choice/Outcome Handling
    if choice == "steal":
        print("You chose to steal the gold...")
        steal()
    elif choice == "listen":
        print("You chose to listen to the man...")
        listen()
    else:
        print("Invalid choice. Try again.")
        talkToMan()

# Stairs Ending
def stairs():
    saveOutcome("Ascended the stairs...")
    # Narrative
    print("The stairs lead to a balcony looking over a courtyard...")
    print("In the courtyard a giant beast guards the exit...")
    print("You jump from the balcony to attack the beast...")
    if sword:
        print("With the sword, you manage to defeat the beast and escape the fortress...")
        saveOutcome("Escaped the fortress with the sword")
    else:
        print("Without a weapon, you are easily defeated by the beast and die in the courtyard...")
        saveOutcome("Died in the courtyard")
    readOutcomes()

# Gate Ending
def gate():
    saveOutcome("Pushed open the gate...")
    # Narrative
    print("The gate leads to a open courtyard...")
    print("In the courtyard a giant beast guards the exit...")
    print("You attack the beast...")
    if sword:
        print("Even With the sword, you are unable to defeat the beast as it towers over you...")
        saveOutcome("Died in the courtyard")
    else:
        print("Without a weapon, you are easily defeated by the beast and die in the courtyard...")
        saveOutcome("Died in the courtyard")
    readOutcomes()

# Steal Ending
def steal():
    saveOutcome("Decided to steal the gold...")
    # Narrative
    print("You attempt to steal the gold, but the man notices...")
    print("The man, in a fit of rage, attacks you...")
    print("You try to fight back, but the man is a wizard and you are defeated...")
    saveOutcome("Died to the wizard")
    readOutcomes()

# Listen Ending
def listen():
    saveOutcome("Decided to listen to the man...")
    # Narrative
    print("You listen to the man's story and learn about the fortress's history...")
    print("The man, grateful for your kindness, reveals a secret passage and gives you his gold...")
    print("You use the secret passage to find your way out of the fortress...")
    saveOutcome("Escaped the fortress with the gold")
    readOutcomes()

def leaveFortress():
    saveOutcome("Left the fortress")

def saveOutcome(outcome):
    with open("adventure_outcomes.txt", "a") as file:
        file.write(outcome + "\n")

def readOutcomes():
    with open("adventure_outcomes.txt", "r") as file:
        print("\nAdventure Outcomes:")
        print(file.read())

startAdventure()