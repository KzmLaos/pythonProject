def movements():
    path = ["Move Forward", 10, "Move Backward", 5, "Turn left", 3, "Turn right", 1]
    return path


def run():
    print("Moving...")
    pathList = movements()
    for i in range(4):
        print(f"{pathList[2*i]} for {pathList[2*i+1]} steps")

run()
