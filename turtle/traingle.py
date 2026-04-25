import turtle

screen = turtle.Screen()
screen.bgcolor("pink")

pen = turtle.Turtle()
pen.fillcolor("purple")
pen.begin_fill()

for i in range(3):
    pen.forward(200)
    pen.left(120)

pen.end_fill()

turtle.done()
