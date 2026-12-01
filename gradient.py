import pgzrun,random
WIDTH,HEIGHT=400,400
TITLE="gradient"


def draw():
    w,h=380,100
    r,g,b=0,255,100
    for i in range(25):
        a=Rect((0,0),(w,h))
        a.center=200,200
        screen.draw.filled_rect(a,(r,g,b))
        h=h+10
        w=w-10
        r=r+10
        g=g-10
pgzrun.go()