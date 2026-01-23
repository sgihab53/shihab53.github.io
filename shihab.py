import os
import time
import sys
import random

def effect():
    text = "SHIHAB haker love  https"
    # কালার কোডসমূহ
    GOLD = '\033[38;5;220m'
    FIRE = '\033[38;5;202m'
    WATER = '\033[38;5;45m'
    BRIGHT = '\033[1;37m'
    RESET = '\033[0m'

    for _ in range(30): # ৩০ বার এনিমেশন হবে
        os.system('clear')
        # আগুনের মতো লাল/কমলা ইফেক্ট
        color = random.choice([FIRE, WATER, GOLD, BRIGHT])
        
        print("\n\n\n")
        print(" " * 10 + "🔥 🌊 🔥 🌊 🔥 🌊 🔥 🌊 🔥 🌊")
        print(" " * 15 + color + "--- " + text + " ---" + RESET)
        print(" " * 10 + "🔥 🌊 🔥 🌊 🔥 🌊 🔥 🌊 🔥 🌊")
        
        if color == FIRE:
            print("\n" + " " * 18 + "🔥 IGNITING... 🔥")
        elif color == WATER:
            print("\n" + " " * 18 + "💧 COOLING... 💧")
        elif color == GOLD:
            print("\n" + " " * 18 + "✨ GOLDEN MODE ✨")
        else:
            print("\n" + " " * 18 + "⚡ FLASHING... ⚡")
            
        time.sleep(0.2) # স্পিড কন্ট্রোল

if __name__ == "__main__":
    effect()
