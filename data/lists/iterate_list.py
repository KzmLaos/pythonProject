def directions ():
    directionsList = ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]
    return directionsList

def menu ():
    directionList=directions()
    print("Please select a direction: ")
    for i in range(4):
        print(f"{i}. {directionList[i]}")
    opt = int(input())
    print(f"{opt}:{directionList[opt]}")
    #if opt == 0:
    #    print("Move Forward")
    #elif opt == 1:
    #    print("Move Backward")
    #elif opt == 2:
    #    print("Turn Left")
    #elif opt == 3:
    #    print("Turn Right")

    #a = directions()

def run():
    return menu()

run()


