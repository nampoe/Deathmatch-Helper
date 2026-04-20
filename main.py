import random
import time
import os
import sys
from playsound3 import playsound

sys.stdout.write('\033[?25l')
sys.stdout.flush()

modes_list = [
    "AK-47",
    "AK-47", #uuestaa et saa sama chance ku ct riflet, röpö taku mut ihsm
    "M4A4",
    "M4A1-S",
    "AWP",
    "Desert Eagle"
]

def get_mode():
    return random.choice(modes_list)


modifiers_list = [ # 30% chance to get a modifier, 10% chance to get 2 modifiers 
    "No crouching",
    "Bursts / 1 tap only",
    "Wide swings only",
    "Bodyshots only"
]

def get_modifier():
    if random.random() < 0.1: # 10% chance to get 2 modifiers
        #return random.choice(modifiers) + " and " + random.choice(modifiers)
        #return modifiers_list[0] + " and " + modifiers_list[1] # rn näin ku vaa 2 modifierii, myöhemmin teen paremmin jos jaksaa
        modifier1 = random.choice(modifiers_list)
        modifier2 = random.choice(modifiers_list)
        while modifier2 == modifier1: # varmistetaan että ei saa samaa modifieria kahtena
            modifier2 = random.choice(modifiers_list)
        return modifier1 + " and " + modifier2

    if random.random() < 0.3: # 30% chance to get a modifier
        return random.choice(modifiers_list)

    return "No modifier"

tips_list = [
    "Remember to stay hydrated!",
    "Insta crouching is bad!",
    "Keep your crosshair at head level!",
    "Don't grip your mouse so hard!",
    "Remember to take breaks!",
    "Slow is smooth, smooth is fast!",
    "Visualize whatever you're peeking!",
    "Ensure you're on target before shooting!",
    "Don't play on autopilot!",
    "If you're getting angry, it's time to take a break.",
    "Prioritize A-D movement!",
    "Don't play for K/D!",
    "Accuracy over speed!",
    "You don't HAVE to listen to the tip, but it might help!",
    "You don't HAVE to aim at the head",
    "Even donk has bad days.",
    "Winning every duel is impossible.",
    f"Even the best players only win ~60% of their duels!",

]

def get_tip():
    return random.choice(tips_list)
 
clear = lambda: os.system('cls')

if __name__ == "__main__":
    print("Welcome to the DM pracc helper.")
    print("This program will help you practice your DM skills by telling you which guns to use; and which extra challenges to apply.")
    frequency = input("Input frequency at which the gamemode will change (in minutes): ")

    while True:
        mode = get_mode()
        modifiers = get_modifier()
        tip = get_tip()
        remaining_time = float(frequency) * 60

        clear()
        print(f"Your mode is: \033[92m{mode}\033[0m")
        print(f"Your modifier is: \033[92m{modifiers}\033[0m")
        print(f"\nTip: \033[95m{tip}\033[0m\n")

        while remaining_time > 0:
            remaining_time -= 1
            print(f"\rRemaining time: {remaining_time}     ", end="", flush=True)
            time.sleep(1)
        sound = playsound("sound.wav", block=False)




        

