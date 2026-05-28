# jasmin
# secretnum

import random
import time
y = 5

mode = input("What level (easy, medium, hard): ")
if mode == "easy":
    x = 10
elif mode == "medium":
    x = 50
elif mode == "hard":
    x = 100

b = time.perf_counter()
num = random.randint(1, x)

while True:
    secret = int(input("Guess the number: "))
    if secret == num:
        print("Correct!")

        c = time.perf_counter()
        print("It took you..")
        print(c - b, "seconds")
        print("You got", x - (b- c), "points")
        break

    else:
        if secret > num:
            print("guess is too high")
        if secret < num:
            print("guess is too low")
            y = y - 1
        if y == 0:
            print("you lost!")
            break
        continue
