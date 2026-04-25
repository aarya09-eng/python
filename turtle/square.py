import turtle

square = turtle.Screen()
square.bgcolor("black")

pen = turtle.Turtle()
pen.speed(6)
pen.color("white")
pen.fillcolor("pink")
pen.begin_fill()

sides = 4

angle = 360/sides

for i in range(sides):
    pen.forward(200)
    pen.left(90)

pen.end_fill()


turtle.done()