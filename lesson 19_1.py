import turtle


class RaceTurtle:                                # 🆕 NEW — the blueprint
    def __init__(self, name, colour):            # 🆕 NEW — build instructions
        self.name = name                         # 🆕 NEW — remember my name
        self.colour = colour                     # 🆕 NEW — remember my colour
        self.body = turtle.Turtle()              # 🆕 NEW — my turtle on screen
        self.body.shape("turtle")                # 🆕 NEW
        self.body.color(colour)                  # 🆕 NEW

rocket = RaceTurtle("Rocket", "red")             # 🆕 NEW — build object 1
umair = RaceTurtle("apple","blue")
print("I built", rocket.name)                    # 🆕 NEW
harel = RaceTurtle("banana","gold")
for i in range (4):
    harel.body.left(90)
    harel.body.forward(100)
    harel.body.right(90)
    harel.body.forward(100)
    

rocket.body.forward(10)
umair.body.backward(20)


turtle.done()
