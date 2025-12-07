def art_box (name):
    print("*"* len(name))
    print(name)
    print("*"* len(name))

def lower_case(name):
    print(name.lower())

def upper_case(name):
    print(name.upper())

def word_reverse(name):
    print(''.join(reversed(name)))

def lower_or_upper(name):
    print("How many times to display the word?: ")
    repeat = int(input())
    for i in range (repeat):
        if i%2 == 0:
            lower_case(word)
        else:
            upper_case(word)


print("Give me a word")
word = str(input())
print("Choose:\n"
      "1)Box\n"
      "2)Upper\n"
      "3)Lower\n"
      "4)Reverse\n"
      "5)Lower or upper\n")
option = int(input())
if (option==1):
    art_box(word)
elif(option==2):
    upper_case(word)
elif(option==3):
    lower_case(word)
elif(option==4):
    word_reverse(word)
elif(option==5):
    lower_or_upper(word)


