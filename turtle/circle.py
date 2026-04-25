import turtle

screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()

pen.speed(6)
pen.color("white")
pen.fillcolor("purple")

pen.begin_fill()
pen.circle(100)

pen.end_fill()
pen.hideturtle()

turtle.done()