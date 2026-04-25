import turtle 

screen = turtle.Screen()
screen.bgcolor("pink")
pen = turtle.Turtle()
pen.speed(10)
pen.color("blue")
pen.fillcolor("purple")

pen.begin_fill()

for i in range(2):
    pen.forward(200)
    pen.left(120)
    pen.forward(120)
    pen.left(60)

pen.end_fill()
pen.hideturtle()

turtle.done()