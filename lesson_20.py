import turtle
import random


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


superman = RaceTurtle("Superman", "orange", 100)
flash = RaceTurtle("Flash", "red", 50)
rocket = RaceTurtle("Rocket", "gray", 0)
spiderman = RaceTurtle("Spider-Man", "blue", -50)
batman = RaceTurtle("Batman", "black", -100)

heroes = [superman, flash, rocket, spiderman, batman]

for step in range(50):
    for h in heroes:
        h.move_random()

turtle.done()
