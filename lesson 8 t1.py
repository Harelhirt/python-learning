import turtle

pen = turtle.Turtle()
pen.speed(0)

colours = ["red", "orange", "gold", "green", "blue", "purple"]

for petal in range(6):
    pen.color(colours[petal])
    pen.begin_fill()

    for side in range(3):
        pen.forward(120)
        pen.right(120)

    pen.end_fill()
    pen.right(60)

turtle.done()
