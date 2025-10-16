import turtle as t
from turtle import Turtle
import time

def p1_up(): p1.setheading(90)
def p1_down(): p1.setheading(270)
def p1_left(): p1.setheading(180)
def p1_right(): p1.setheading(0)
def p2_up(): p2.setheading(90)
def p2_down(): p2.setheading(270)
def p2_left(): p2.setheading(180)
def p2_right(): p2.setheading(0)

wn = t.Screen()
wn.setup(width=600, height=600)


running = True
while running:
    wn.bgcolor('black')

    p1 = Turtle()
    p2 = Turtle()

    tail1 = []
    tail2 = []

    p1.color('blue')
    p2.color('red')

    p1.up(); p2.up()
    # p1.sety(-220)
    # p2.sety(220)
    p1.goto(0,-220)
    p2.goto(0, 220)
    p1.setheading(90)
    p2.setheading(270)
    p1.down(); p2.down()

    wn.listen()
    wn.onkeypress(p1_up, 'w')
    wn.onkeypress(p1_down, 's')
    wn.onkeypress(p1_left, 'a')
    wn.onkeypress(p1_right, 'd')
    wn.onkeypress(p2_up, 'Up')
    wn.onkeypress(p2_down, 'Down')
    wn.onkeypress(p2_left, 'Left')
    wn.onkeypress(p2_right, 'Right')

    in_game = True
    while in_game:
        p1.forward(20)
        p2.forward(20)

        for p in (p1, p2):
            x, y = p.xcor(), p.ycor()
            if abs(x) > 300 or abs(y) > 300:
                in_game = False

        wn.update()
        time.sleep(0.05)

    wn.clearscreen()


    
