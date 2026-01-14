import pyautogui as py

import time

print("We are automating whatsapp")

time.sleep(3)

py.press("win")

time.sleep(1)

py.write("whatsapp")

time.sleep(1)

py.press("enter")

time.sleep(1)

py.hotkey("ctrl","f")

time.sleep(1)

py.write("Bikas")

time.sleep(1)

py.press("enter")

time.sleep(1)

message = "Hi, sir how are you, This is bot message."

py.write(message)

time.sleep(1)

py.press("enter")

print("Automation task is completed")