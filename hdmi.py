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
    0xFF0000,  # red
    0xFFAC1C,  # orange
    0xFF9600,  # yellow
    0x00FF00,  # green
    0x00FFFF,  # cyan
    0x0000FF,  # blue
    0xB400FF,  # purple
    0xFF32C8,  # pink
]

#clear = 0x000000

animationTime = .01

x = 892837298342



r = 0xFF0000 # red
o = 0xFFAC1C # orange
y = 0xFF9600 # yellow
g = 0x00FF00 # green
c = 0x00FFFF # cyan
b = 0x0000FF # blue
v = 0xB400FF # purple (violet)
m = 0xFF32C8 # pink (magenta?)
k = 0x000000 # black (off)
w = 0xFFFFFF # white (on)




keyframes = [
    [
        [k,k,k,k,k,k,k,k],
        [k,k,k,k,k,k,k,k],
        [k,k,k,k,k,k,k,k],
        [k,k,k,k,k,k,k,k],
        [k,k,k,k,k,k,k,k],
        [k,k,k,k,k,k,k,k]
    ],
]


logoCoords = [4, 3]
direction = [1, 1]


def animate(frame):
    flat = [element for row in keyframes[frame] for element in row]
    for i in range(len(flat)):
        if flat[i] == x:
            pixels[i] = currentColor
        else:
            pixels[i] = flat[i]
    pixels.show()



def generateRandom():
    for i in range(pixel_num):
        pixels[i] = currentColor
    pixels.show()
    
def clear():
    for i in range(pixel_num):
        pixels[i] = (0, 0, 0)
    pixels.show()

def clearFrame():
    global keyframes
    keyframes = [
        [
            [k,k,k,k,k,k,k,k],
            [k,k,k,k,k,k,k,k],
            [k,k,k,k,k,k,k,k],
            [k,k,k,k,k,k,k,k],
            [k,k,k,k,k,k,k,k],
            [k,k,k,k,k,k,k,k]
        ],
    ]

prevOne = 0
currOne = 0

prevTwo = 0
currTwo = 0


currentColor = random.choice(colors)

while True:
    
    clearFrame()


    if (logoCoords[0]>= 7):
        direction[0] = -1
        currentColor = random.choice(colors)
    elif (logoCoords[0] <= 0):
        direction[0] = 1
        currentColor = random.choice(colors)


    if (logoCoords[1] >= 5):
        direction[1] = -1
        currentColor = random.choice(colors)
    elif (logoCoords[1] <= 0):
        direction[1] = 1
        currentColor = random.choice(colors)

    logoCoords[0] += direction[0]
    logoCoords[1] += direction[1]

    keyframes[0][logoCoords[1]][logoCoords[0]] = x


    animate(0)
    time.sleep(.2)