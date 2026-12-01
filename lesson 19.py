import turtle

# 🐢 turtle number 1
t1 = turtle.Turtle()
t1.shape("turtle")
t1.color("red")
t1_name = "Rocket"
t1_speed = 10

# 🐢 turtle number 2
t2 = turtle.Turtle()
t2.shape("turtle")
t2.color("blue")
t2_name = "Flash"
t2_speed = 7

t1.forward(t1_speed)
t2.forward(t2_speed)

turtle.done()
