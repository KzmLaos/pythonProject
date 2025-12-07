def observed():
    observation = []
    for i in range(7):
        value = input("Please enter a observation: ")
        observation.append(value)

    return observation

def run():
    print("Counting observations...")
    l = observed()
    observation_counting = set() #Tuples set
    while len(l) > 0:
        value = l.pop(0)
        counter = 1
        lenght = len(l)
        for i in range(lenght):
            if (l[lenght - 1 - i]== value):
                counter = counter + 1
                l.pop(lenght-1-i)
        observation_counting.add((value, counter))
    for elem in observation_counting:
        print(f"{elem[0]} is observed {elem[1]} times")
    #print(observation_counting)
run()





