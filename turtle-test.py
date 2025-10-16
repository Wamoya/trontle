# Simple proof of concept by ChatGPT

import turtle
import time

# --- Screen ---
wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.title("Tron con Turtle")
wn.tracer(0)

# --- Player 1 ---
p1 = turtle.Turtle()
p1.color("cyan")
p1.shape("square")
p1.penup()
p1.goto(-100, 0)
p1.setheading(0)
p1.pendown()

# --- Player 2 ---
p2 = turtle.Turtle()
p2.color("orange")
p2.shape("square")
p2.penup()
p2.goto(100, 0)
p2.setheading(180)
p2.pendown()

# --- Controls ---
def p1_left(): p1.left(90)
def p1_right(): p1.right(90)
def p2_left(): p2.left(90)
def p2_right(): p2.right(90)

wn.listen()
wn.onkeypress(p1_left, "a")
wn.onkeypress(p1_right, "d")
wn.onkeypress(p2_left, "Left")
wn.onkeypress(p2_right, "Right")

# --- Game loop ---
running = True
while running:
    p1.forward(2)
    p2.forward(2)

    # Simple border collision
    for p in (p1, p2):
        x, y = p.xcor(), p.ycor()
        if abs(x) > 290 or abs(y) > 290:
            running = False

    wn.update()
    time.sleep(0.1)

wn.bye()
