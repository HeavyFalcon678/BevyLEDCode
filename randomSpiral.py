import board
import neopixel
import random
import time
from digitalio import *

pixel_pin = board.IO18
pixel_num = 48

button_one = DigitalInOut(board.IO45)
button_two = DigitalInOut(board.IO2)
button_one.direction = Direction.INPUT
button_two.direction = Direction.INPUT
button_one.pull = Pull.UP
button_two.pull = Pull.UP


pixels = neopixel.NeoPixel(pixel_pin, pixel_num, brightness=0.1, auto_write=False)

colors = [
    (255, 0, 0), # red
    (255, 150, 0), # yellow
    (0, 255, 0), # green
    (0, 255, 255), # cyan
    (0, 0, 255), # blue
    (180, 0, 255) # purple
]


def generateRandom():
    for i in range(pixel_num):
        pixels[i] = random.choice(colors)
    pixels.show()
    
def clear():
    for i in range(pixel_num):
        pixels[i] = (0, 0, 0)
    pixels.show()

prevOne = 0
currOne = 0

prevTwo = 0
currTwo = 0


generateRandom()

print("Go")

while True:
    currOne = not button_one.value
    currTwo = not button_two.value

    if currOne and not prevOne:
        generateRandom()

    elif currTwo and not prevTwo:
        clear()

    prevOne = currOne
    prevTwo = currTwo

    time.sleep(0.01)
