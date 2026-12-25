import turtle
import colorsys
import random
import math

random.seed(7)  
TILT = 0.45
screen = turtle.Screen()
screen.setup(780,480)
screen.bgcolor('#03030b')
screen.tracer(0)
screen.colormode(1.0)

t= turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()
def glow(h, v=1.0):
    return colorsys.hsv_to_rgb(h % 1, 0.7, v)


def place(x,y):
    y *= 0.55
    c, s= math.cos(TILT), math.sin(TILT)
    t.goto(x* c-y* s, x* s+y* c)
    
def stars():
    for i in range(140):
        x= random.randint(-385 , 385)
        y= random.randint(-235 , 235)
        t.goto(x, y)
        t.dot(random.randint(1, 3), "white")
        
def dust(spin):
    for i in range (900):
        r = random.gauss(0,120)
        a = random.uniform(0, 6.283) + spin
        place(r*math.cos(a), r*math.sin(a))
        t.dot(random.randint(2 ,4), glow(0.7 , 0.3))
        
def arms(count, spin):
    for i in range (count):
        for k in range (4):
            d = i/count
            a= k *math.pi/2+ d*5.5 + spin
            r= 10+d *290
            s=4+d*26
            x= r*math.cos(a)+random.gauss(0, s)
            y= r*math.sin(a)+random.gauss(0, s)
            place(x,y)
            hue= 0.13 - d * 0.55
            v= random.uniform(0.6,1)
            size = random.randint(2, 4)
            t.dot(size, glow(hue, v))
            
def core(spin):
    for _ in range(260):
        r= random.gauss(0, 26)
        a= random.uniform(0, 6.283)  + spin    
        place(r*math.cos(a), r*math.sin(a))
        t.dot(random.randint(2, 5), glow(0.12))
        
def sparkle(spin):
    for _ in range(40):
        r = random.gauss(0, 150)
        a= random.uniform(0, 6.283) + spin
        place(r*math.cos(a), r*math.sin(a))
        t.dot(random.randint(5 , 8)  ,"white")
        
spin = 0
progress = 0  # Starts at 0 and grows until the full galaxy appears

def animate():
    global spin, progress
    t.clear()
    random.seed(7)
    stars()
    dust(spin)
    arms(progress, spin)   # Draws more of the spiral each frame
    if progress >= 900:
        core(spin)
        sparkle(spin)
    t.goto(0, 0)
    t.dot(26, "#fff3c4")
    screen.update()
    spin += 0.03        # Keeps it rotating
    if progress < 900:
        progress += 50     # Speed at which the arms grow in
    screen.ontimer(animate, 30)

animate()
turtle.done()


