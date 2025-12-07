#Initialise an empty dictionary
d = {}
dictio = dict()
#Initialise non empty dictionary
phonebook = {"Thomas": 838723, "Aga": 723923, "MD": 737282}
#Print full dictionary
print(phonebook)
#Print / access individual elements
name = input("Who you wanna call: ")
if name in phonebook:
    print(f"Calling...{phonebook[name]}")
else:
    print(f"No one for {name}")

#Zipping two lists together to compose a dictionary

names = ["Gary", "Ian", "Laura"]
age = [56, 21, 16]
people = dict(zip(names, age))
print(people)
#Traversing dictionaries - accesing keys/values/both
for thing in people:
    print(thing)
for thing in people.values():
    print(thing)
for thing in people.keys():
    print(thing)
for k, v in people.items():
    print(f"Person {k} is {v} years old")


