import pgzrun, random

WIDTH = 600
HEIGHT = 600
CENTER_X = WIDTH/2
CENTER_Y = HEIGHT/2
FINALLEVEL = 8
CENTER = (CENTER_X,CENTER_Y)
SPEED = 10

gameover = False
gamecomplete = False
currentlevel = 1

ITEMS = ["battery","bottle","chips","bag"]
items = []
animations = []

def draw():
    screen.blit("background",(0,0))

def makerandomitem(numberofitems):
    itemstocreate = ["paper"]
    for i in range(0,numberofitems):
        randomitem = random.choice(ITEMS)
        itemstocreate.append(randomitem)
    return itemstocreate
        
    



pgzrun.go()
