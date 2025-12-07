#Initialise empty set

s = set()

#Initialise non empty set

colours = {"blue", "red", "yellow", "purple", "red"}

print(colours)

#Adding some elements into a set
colours.add("green")
colours.add("navy blue")
print(colours)
colours.union({"black","magenta","crimson","brown","purple"})

#Remove items from a set

if "yellow" in colours:
    colours.remove("yellow")
print(colours)

#Sets are heterogeneus and duplicates are not allowed
colours.add(99)
colours.add(True)
print(colours)

#Check membership
if "yellow" in colours:
    print("yay, I like yellow")
else:
    print("Sad day, no yellow :(")

c = {"brown","turquise","cyan","coquelicot","pink","red"}

#Union = Join two sets together, not keeping duplicates together
c2 = colours.union(c)
print (f"c is {c}")
print(f"c2 is {c2}")
print(f"colours is {colours}")

#Intersection - looking at common values of 2 collections
c3 = c.intersection(colours)
print(f"c3 is {c3}")

#Difference - keep an element of one set, that not part from the other

c4 = colours.difference(c)
c5 = c.difference(colours)
print(f"c4 is {c4}")
print(f"c5 is {c5}")
