import turtle
from random import choice
colors = ["blue","red","yellow","green","orange"]


pen = turtle.Turtle()
pen.pensize(3)
pen.speed(10000)

def square(size, colour):
    pen.color(colour)
    for side in range(4):
        pen.forward(size)
        pen.right(90)

for i in range(1,200,3):
    square(i,choice(colors))
    square(i+1, choice(colors))
    square(i+2, choice(colors))

turtle.done()

