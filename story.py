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

# Leave Fortress - Bird | Caverns
def leaveFortress():
    saveOutcome("Left the fortress...")
    # Narrative
    print("You exit into a forest. A large bird sits perched on a rock...")
    print("Opposite of the bird looks like a path down")
    # Decision
    choice = input("Do you approach the bird or follow the path? (bird/path): ").lower()
    # Choice/Outcome Handling
    if choice == "bird":
        print("You chose to approach the bird...")
        bird()
    elif choice == "path":
        print("You chose to follow the path...")
        path()
    else:
        print("Invalid choice. Try again.")
        leaveFortress()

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
    
# Approach Bird - Fall | Return
def bird():
    saveOutcome("Decided to approach the bird...")
    # Narrative
    print("While approaching the bird, the large mounds of bones and skeletons become apparent...")
    # Decision
    choice = input("Do you proceed to the bird or turn back? (proceed/return): ").lower()
    # Choice/Outcome Handling
    if choice == "proceed":
        print("You chose to proceed to the bird...")
        print("While approaching the bird, the ground caves in and you fall into a room with a man.")
        talkToMan()
    elif choice == "return":
        print("You chose to turn back...")
        turnBack()
    else:
        print("Invalid choice. Try again.")
        bird()

# Path - Turn back
def path():
    saveOutcome("Decided to descend the path...")
    # Narrative
    print("While descending the path, you find yourself approaching a cavern full of monsters...")
    print("The caverns are too dangerous and you turn back...")
    turnBack()

# Turn Back - Mountain | River
def turnBack():
    saveOutcome("Decided to turn back...")
    # Narrative
    print("You turn back and notice a bridge...")
    print("You cross tha bridge and see a mountain and a river...")
    # Decision
    choice = input("Do you approach the mountain or the river? (mountain/river): ").lower()
    # Choice/Outcome Handling
    if choice == "mountain":
        print("You chose to approach the mountain...")
        mountain()
    elif choice == "river":
        print("You chose to approach the river...")
        river()
    else:
        print("Invalid choice. Try again.")
        turnBack()

# River - Up | Down
def river():
    saveOutcome("Decided to go to the river...")
    # Narrative
    print("At the river there is a man in a boat rowing down stream...")
    print("The man offers to take you down the river...")
    print("But not up")
    # Decision
    choice = input("Do you join the man or swim upstream? (join/swim): ").lower()
    # Choice/Outcome Handling
    if choice == "join":
        print("You chose to join the man...")
        joinMan()
    elif choice == "swim":
        print("You chose to swim upstream...")
        swim()
    else:
        print("Invalid choice. Try again.")
        river()
    
# Join Man Ending
def joinMan():
    saveOutcome("Decided to join the man...")
    # Narrative
    print("You join the man and he takes you down the river...")
    print("The river drops in a waterfall that leads to the cavern...")
    print("You are ill equipped and the caverns are too dangerous...")
    saveOutcome("You died in the caverns")
    readOutcomes()

# Swim Ending
def swim():
    saveOutcome("Decided to swim upstream...")
    # Narrative
    print("You attempt to swim upstream, but the current is too strong...")
    print("You are swept away and eventually drown in the river...")
    saveOutcome("Died in the river")
    readOutcomes()

# Mountain Ending
def mountain():
    saveOutcome("Decided to go to the mountain...")
    # Narrative
    print("You climb the mountain to find a small village where you rest...")
    saveOutcome("Found a village at the mountain")
    readOutcomes()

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

def saveOutcome(outcome):
    with open("adventure_outcomes.txt", "a") as file:
        file.write(outcome + "\n")

def readOutcomes():
    with open("adventure_outcomes.txt", "r") as file:
        print("\nAdventure Outcomes:")
        print(file.read())

startAdventure()