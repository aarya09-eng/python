import turtle

star = turtle.Turtle()

star.right(75)
star.forward(300)
star.fillcolor("pink")

star.begin_fill()+
for i in range(4):
    star.right(144)
    star.forward(300)
star.end_fill()

turtle.done()