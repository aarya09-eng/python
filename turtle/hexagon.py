import turtle

screen = turtle.Screen()
screen.bgcolor("blue")
pen = turtle.Turtle()

pen.speed(8)
pen.fillcolor("purple")
pen.begin_fill()
side = 6

angle = 360/side

for i in range(side):
    pen.forward(150)
    pen.left(angle)

pen.hideturtle()


pen.end_fill()

turtle.done()