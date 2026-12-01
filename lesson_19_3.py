import turtle
import random

class RaceTurtle:
    def __init__(self, name, colour, speed, y):
        self.name = name
        self.colour = colour
        self.speed = "fastest"
        self.body = turtle.Turtle()
        self.body.shape("turtle")
        self.body.color(colour)
        self.body.penup()
        self.body.goto(-200, y)
        self.body.pendown()

    def move(self):                                  # 🆕 NEW — a method
        self.body.forward(self.speed)                # 🆕 NEW — move by MY speed
    def move_random(self):
        speed = random.randint(1,30)
        if speed > 26:
            self.body.forward(speed*2)
        elif speed >20 and speed <=26:
            self.body.backward(speed/2)
        else:
            self.body.forward(speed)
    def celebrate(self):                                         # 🆕 NEW
        for spin in range(4):                                    # 🆕 NEW — spin round
            self.body.right(90)                                  # 🆕 NEW
        self.body.write(self.name + " is the best! 🏆",          # 🆕 NEW
                        font=("Arial", 14, "bold"))              # 🆕 NEW




superman = RaceTurtle("superman","orange",15,0)
rocket = RaceTurtle("Rocket", "gray", 10, 50)
flash = RaceTurtle("Flash", "red", 7, -50)
spiderman = RaceTurtle("spiderman", "blue", 10, 100)
batman = RaceTurtle("batman", "black", 7, -100)

heros = [superman,rocket,flash,spiderman,batman]

for step in range(20):                               # 🆕 NEW — 20 moves each
    for each in heros:
        each.move_random()
        if each.body.xcor() > 0:
            each.celebrate()
            turtle.done()
