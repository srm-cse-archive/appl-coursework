import pyautogui as pt
import time

limit = input("Enter limit:")
#message = input("Enter message:")
message='.) hi Ganesh'
i = 1
time.sleep(5)

while i < int(limit):
    pt.write(str(i)+message)
    # the message is written where -
    # the cursor belongs      

    pt.press("enter")

    i+=1 