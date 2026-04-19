import random
import time
import os

modes = [
    "AK-47",
    "M4A4",
    "M4A1-S",
    "AWP",
    "AK-47 Using !hs",
]

def get_mode():
    return random.choice(modes)

modifiers = [ # 30% chance to get a modifier, 10% chance to get 2 modifiers 
    "No crouching",
    "Bursts / 1 tap only",
]

def get_modifier():
    if random.random() < 0.1: # 10% chance to get 2 modifiers
        #return random.choice(modifiers) + " and " + random.choice(modifiers)
        return modifiers[0] + " and " + modifiers[1] # rn näin ku vaa 2 modifierii, myöhemmin teen paremmin jos jaksaa
    if random.random() < 0.3: # 30% chance to get a modifier
        return random.choice(modifiers)

    return "No modifier"


if __name__ == "__main__":
    print("Welcome to the DM pracc helper.")
    print("This program will help you practice your DM skills by telling you which guns to use; and which extra challenges to apply.")
    frequency = input("Input frequency at which the gamemode will change (in minutes): ")

    while True:
        print(f"Your mode is: \033[92m{get_mode()}\033[0m")
        print(f"Your modifier is: \033[92m{get_modifier()}\033[0m")
        time.sleep(float(frequency) * 60)
        clear = lambda: os.system('cls')
        clear()
