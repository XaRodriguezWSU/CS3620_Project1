def startAdventure():
    print("You awake in a mysterious fortress...")
    choice = input("Do you want to explore the fortress or leave through the door? (explore/leave): ").lower()
    if choice == "explore":
        exploreFortress()
    elif choice == "leave":
        leaveFortress()
    else:
        print("Invalid choice. Try again.")
        startAdventure()

startAdventure()