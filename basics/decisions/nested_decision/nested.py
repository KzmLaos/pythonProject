print("What type of cover does the book have (hard / soft)?: ")
cover_book = input()
if (cover_book == "soft"):
    print("Is the book perfect-bound?")
    answer = input()
    if (answer == "yes"):
        print("Soft cover, Perfect bound books are very popular!")
    else:
        print("Soft covers with coils or stitches are great for short books.")
if (cover_book == "hard"):
    print("Books with hard covers can be more expensive!")