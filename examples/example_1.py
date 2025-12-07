print("What is your height?: ")
height = int(input())
for diamonds in range(1, height+1, 1):
    print("*"* diamonds)
for diamonds in range (0, height, 3):
    print("*"* diamonds)
