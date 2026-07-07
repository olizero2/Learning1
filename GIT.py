import random

names = ["zuzanna", "klara", "martyna"]

possibilites = [1,2,3,4,5,6]
greetings = ["Hi!", "Bye!", "What do you want?", "Where are you?"]
for name in names:
    ran = random.choice(greetings)
    print(f"{ran}, {name}!")

for num in possibilites:
    chosen = random.choice(possibilites)
    print("num")
