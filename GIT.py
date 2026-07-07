import random

names = ["zuzanna", "klara", "martyna"]

possibilites = [1,2,3,4,5,6]
rare = 100
randomnum = random.randint(0, 100)

greetings = ["Hi!", "Bye!", "What do you want?", "Where are you?"]
for name in names:
    ran = random.choice(greetings)
    print(f"{ran}, {name}!")

if randomnum == 1:
    print("No way! 7?? How is that possible?")

else:
    chosen = random.choice(possibilites)

    if chosen == 1:
        print("unlucky, just 1!")

    elif chosen == 2:
        print("I guess, 2")

    elif chosen == 3:
        print("Well thats something, 3")

    elif chosen == 4:
        print("You're getting there, 4")

    elif chosen == 5:
        print("Thats amazing, im happy for you, 5")

    elif chosen == 6:
        print("I cannot believe it, 6!!")