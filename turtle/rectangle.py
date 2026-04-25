import turtle

screen = turtle.Screen()
screen.bgcolor("pink")

pen = turtle.Turtle()
pen.color("blue")
pen.fillcolor("blue")
pen.begin_fill()

for i in range(2):
    pen.forward(200)
    pen.left(90)
    pen.forward(120)
    pen.left(90)


pen.end_fill()
turtle.done()