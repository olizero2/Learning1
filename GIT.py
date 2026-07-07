import random

names = ["zuzanna", "klara", "martyna"]

possibilites = [1,2,3,4,5,6]
greetings = ["Hi!", "Bye!", "What do you want?", "Where are you?"]
for name in names:
    ran = random.choice(greetings)
    print(f"{ran}, {name}!")

for num in possibilites:
    chosen = random.choice(possibilites)


if num == 1:
    print("unlucky, just 1!")

elif num == 2:
    print("I guess, 2")

elif num == 3:
    print("Well thats something, 3")

elif num == 4:
    print("You're getting there, 4")

elif num == 5:
    print("Thats amazing, im happy for you, 5")

elif num == 6:
    print("I cannot believe it, 6!!")