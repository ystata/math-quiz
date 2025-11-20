# Math game
import random
x = random.randint(1,10)
y = random.randint(1,10)
while True:
    print("1. Main")
    print("2. Quit")
    cois = int(input("= "))
    if cois == 1:
        print("--Level--")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Extreme")
        play = int(input("= "))
        if play == 1:
            print("Level Easy")
            print(x, "+", y)
            ans = int(input("= "))
            if ans == (x+y):
                print("The answer is", x+y)
                print("Good, you got it right.")
                break
            else:
                print("Try again!")
        elif play == 2:
            print("Level Medium")
            print(x, "/", y)
            ans = int(input("= "))
            if ans == (x/y):
                print("The answer is", x/y)
                print("Good, you got it right.")
                break
            else:
                print("Try again!")
        elif play == 3:
            print("Level Hard")
            print(x, "*", y)
            ans = int(input("= "))
            if ans == (x*y):
                print("The answer is", x*y)
                print("Good, you got it right.")
                break
            else:
                print("Try again!")
        elif play == 4:
            print("Level Extreme")
            print("x + y * y= ", x+y*y)
            print("y = ", y)
            print("x = ?")
            ans = int(input("= "))
            if ans == (x):
                print("The answer is", x)
                print("Good, you got it right.")
                break
            else:
                print("Try again!")
        else:
            print("Are you playing the game?")
    else:
        print("Thank you for playing")
        break