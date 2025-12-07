print("What strange markings do you see?: ")
markings_1 = input()
print("\nIdentifying...")
for positions in range(0, len(markings_1), 1):
    print("index", positions, ":", markings_1 [positions])

print("\nDone!")