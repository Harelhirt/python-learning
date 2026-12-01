import turtle
import random

FINISH = 250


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

    def has_finished(self):
        return self.body.xcor() > FINISH

    def celebrate(self):                                              # 🆕 NEW
        for spin in range(8):
            self.body.right(45)
        self.body.write("  " + self.name + " WINS! 🏆", font=("Arial", 14, "bold"))
    def celebrate2(self):
        colours = ["red", "orange", "yellow", "green", "blue", "purple", "pink"]
        self.body.shapesize(2)
        colour_index = 0

        def change_colour():
            nonlocal colour_index
            self.body.color(colours[colour_index])
            colour_index = (colour_index + 1) % len(colours)
            turtle.ontimer(change_colour, 200)

        change_colour()

def draw_finish():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    pen.goto(FINISH, 150)
    pen.pendown()
    pen.pensize(5)
    pen.goto(FINISH, -150)


draw_finish()

superman = RaceTurtle("Superman", "orange", 100)
flash = RaceTurtle("Flash", "red", 50)
rocket = RaceTurtle("Rocket", "gray", 0)
spiderman = RaceTurtle("Spider-Man", "blue", -50)
batman = RaceTurtle("Batman", "black", -100)

heroes = [superman, flash, rocket, spiderman, batman]

winner = None                                                         # 🆕 NEW — no winner yet

while winner is None:                                                 # 🆕 CHANGED — race until someone wins
    for h in heroes:
        h.move_random()
        if h.has_finished():                                          # 🆕 NEW — ask the hero
            winner = h                                                # 🆕 NEW — remember who
            break                                                     # 🆕 NEW — stop moving the others

winner.celebrate()                                                    # 🆕 NEW
winner.celebrate2()
print("The winner is", winner.name)                                   # 🆕 NEW

turtle.done()
