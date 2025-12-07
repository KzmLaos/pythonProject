print("How many live cables should I avoid?: ")
avoid = int(input())
print()
live_cables = 0
while avoid > live_cables:
    live_cables += 1

    print(f"Avoiding...Done! {live_cables} live cable avoided!")

print("\nAll live cables have been avoided.")
