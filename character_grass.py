from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 400
y = 90
count = 5
radius = math.radians(-90)
while (True):
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    if (count == 0):
        x += 2
        if (x >= 780):
            x = 780
            count = 1
    elif (count == 1):
        y += 2
        if (y >= 555):
            y = 555
            count = 2
    elif (count == 2):
        x -= 2
        if (x <= 20):
            x = 20
            count = 3
    elif (count == 3):
        y -= 2
        if (y <= 90):
            y = 90
            count = 4
    elif (count == 4):
        x += 2
        if (x >= 400):
            x = 400
            count = 5
    elif (count == 5):
        x = 400 + 235 * math.cos(radius)
        y = 325 + 235 * math.sin(radius)
        radius += math.radians(-1)
        if (radius <= math.radians(-450)):
            radius = math.radians(-90)
            count = 0

    delay(0.01)

close_canvas()
