import turtle


class RaceTurtle:
    def __init__(self, name, colour, speed, y):          # 🆕 CHANGED — speed and y added
        self.name = name
        self.colour = colour
        self.speed = speed                               # 🆕 NEW — remember my speed
        self.body = turtle.Turtle()
        self.body.shape("turtle")
        self.body.color(colour)
        self.body.penup()                                # 🆕 NEW — don't draw while moving to start
        self.body.goto(-200, y)                          # 🆕 NEW — go to the start line
        self.body.pendown()                              # 🆕 NEW

    def square(self):
        for i in range(4):
            self.body.forward(100)
            self.body.left(90)
                                    
    def tri (self):
        for i in range(3):
            self.body.forward(100)
            self.body.left(120)
    

rocket = RaceTurtle("Rocket", "pink", 10, 50)             # 🆕 CHANGED
flash = RaceTurtle("Flash", "blue", 7, -50)              # 🆕 NEW — object 2!
fire  = RaceTurtle("Fire","red", 20,0)

flash.square()
rocket.square()
fire.square()
flash.tri()
rocket.tri()
fire.tri()

flash.body.circle(100)

turtle.done()
