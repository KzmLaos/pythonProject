def directions():
    directionsList = ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]
    return directionsList

def menu():
    directionsList = directions()
    print("Please select a direction: ")
    for i in range(4):
        print(f"{i}: {directionsList[i]}")
    opt = int(input())
    print(f"{opt}:{directionsList[opt]}")

    return directionsList[opt]


def run():
    route = []
    print("Working out escape route...")
    for i in range(5):
        route.append(menu())
    print(route)
run()





