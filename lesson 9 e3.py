import turtle



pen = turtle.Turtle()

pen.shape("turtle")
pen.color("blue")
pen.speed(100000)
pen.pensize(5)


def circle(size):
    for i in range(1,366):
        pen.forward(size)
        pen.left(1) 


circle(1)
circle(2)
circle(3)
circle(4)
circle(5)
circle(6)
circle(7)


turtle.done()