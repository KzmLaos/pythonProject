def interests ():
    print("Enter all your interests, one after another or \"stop\"to stop ")
    s1 = set()
    interest = ""
    while True:
        interest = input()
        if interest == "stop":
            break
        s1.add(interest)
    return s1

def tinderDaSecond():
    print("first person: ")
    p1 = interests()
    print("Second person: ")
    p2 = interests()
    common = p1.intersection(p2)
    if len(common) >= 3:
        print(f"You are a match in heaven! You have {len(common)} interests in common")
    else:
        print("Oh no. It is not gonna work. Find another person.")
tinderDaSecond()



print(interests())