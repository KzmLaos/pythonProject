def likelihood():
    likelihoods = (50, 38, 27, 99, 4)
    min = likelihoods [0]
    for i in range(len(likelihoods)):

        if likelihoods[i] < min:
            min = likelihoods[i]
    return min

def run():
    min_likelihood = likelihood()
    print(f"Minimum likelihood of falling: {min_likelihood}%")

run()