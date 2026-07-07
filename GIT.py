import random

names = ["zuzanna", "klara", "martyna"]
greetings = ["Hi!", "Bye!", "What do you want?", "Where are you?"]
for name in names:
    ran = random.choice(greetings)
    print(f"{ran}, {name}!")
