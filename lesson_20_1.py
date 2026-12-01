import turtle
import random

FINISH = 250                                     # 🆕 NEW — the finish line's x


class RaceTurtle:
    def __init__(self, name, colour, y):
        self.name = name
        self.body = turtle.Turtle()
        self.body.shape("turtle")
        self.body.color(colour)
        self.body.penup()
        self.body.goto(-250, y)
        self.body.pendown()

    def move_random(self):
        self.body.forward(random.randint(1, 10))

    def has_finished(self):                      # 🆕 NEW — a method that answers
        return self.body.xcor() > FINISH         # 🆕 NEW — True or False


def draw_finish():                               # 🆕 NEW — draw the chequered line
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    pen.goto(FINISH, 150)
    pen.pendown()
    pen.pensize(5)
    pen.goto(FINISH, -150)


draw_finish()                                    # 🆕 NEW

superman = RaceTurtle("Superman", "orange", 100)
flash = RaceTurtle("Flash", "red", 50)
rocket = RaceTurtle("Rocket", "gray", 0)
spiderman = RaceTurtle("Spider-Man", "blue", -50)
batman = RaceTurtle("Batman", "black", -100)

heroes = [superman, flash, rocket, spiderman, batman]

for step in range(100):
    for h in heroes:
        h.move_random()

print("Has Superman finished?", superman.has_finished())    # 🆕 NEW

turtle.done()
