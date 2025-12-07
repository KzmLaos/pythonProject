print("Where should I look?: ")
answer = input()
if (answer == "in the bedroom"):
    print("Where in the bedroom should I look?: ")
    look = input()
    if (look == "under the bed"):
        print("Found some shoes but no battery.")
    else:
        print("Found some mess but no battery.")
elif (answer == "in the bathroom"):
    print("Where in the bathroom should I look?: ")
    look_1 = input()
    if (look_1 == "in the bathub"):
        print("Found a rubber duck but no battery.")
    else:
        print("Found a wet surface but no battery.")
elif (answer == "in the lab"):
    print("Where in the lab should I look?: ")
    look_2 = input()
    if (look_2 == "on the table"):
        print("Yes! I found my battery!")
    else:
        print("Found some tools but no battery.")
else:
    print("I do know where that is but I will keep looking.")