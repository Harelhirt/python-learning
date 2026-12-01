import turtle
from random import randint

pen = turtle.Turtle()
pen.shape("turtle")
pen.color("blue")
pen.pensize(5)

def triangle():
    for side in range(3):
        pen.forward(80)
        pen.right(120)
def square():
    for side in range(4):
        pen.forward(80)
        pen.right(90)
def strange_movement():
    pen.forward(randint(1,100))
    pen.right(randint(85,95))


for i in range(10):
    square()
    triangle()
    strange_movement()

turtle.done()

