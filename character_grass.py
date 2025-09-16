from pico2d import *

open_canvas()

grass=load_image('grass.png')
character=load_image('character.png')

n=0
x=400
y=85
while(True):
    if(n==0):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        x += 2
        delay(0.01)
        if(x>=780):
            n+=1
    if (n  == 1):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        y += 2
        delay(0.01)
        if (y >= 550):
            n+=1
    if (n == 2):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        x -= 2
        delay(0.01)
        if (x <= 20):
            n += 1
    if (n == 3):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        y -= 2
        delay(0.01)
        if (y <= 85):
            n+=1
    if(n == 4):
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        x += 2
        delay(0.01)
        if(398 <= x <= 402 and 83 <= y <= 87):
            while(True):
                clear_canvas()
                grass.draw(400, 30)
                character.draw(x, y)
                update_canvas()
                rad = math.atan2(400 - x, 300 - y)
                x -= math.cos(rad) * 2
                y += math.sin(rad) * 2
                delay(0.01)
                if (398 <= x <= 402 and y <= 85):
                    n = 0
                    break

close_canvas()
