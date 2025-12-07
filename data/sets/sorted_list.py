def observed():
    observations = []
    print("Counting observations...")
    for i in range(5):
        observations.append(str(input("Please enter an observation: ")))
    return observations

def remove_observations(observations_list):
    print("Do you want to remove an observation?")
    remove = str(input("yes or no"))
    while remove == "yes":
        print("What observation do you wish to remove?")
        remove_item = str(input())
        observations_list.remove(remove_item)
        remove = str(input("Do you want to remove an observation? yes or no"))

def run():
    observed_1 = observed()
    remove_observations(observed_1)
    #print(observed_1)


run()






