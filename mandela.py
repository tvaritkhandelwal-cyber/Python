import turtle
pen = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Neon Mandela")

pen.speed("fastest")
pen.hideturtle()

colors = ["red","orange","yellow","lime","cyan","violet","pink","white"]
for i in range(80):
    pen.pencolor(colors[i % len(colors)])
    pen.width(2)
    pen.forward(i * 2)
    pen.right(91)

pen.penup()
pen.goto(0,-60)
pen.setheading(90)
pen.pendown()
pen.color("gold","yellow")
pen.begin_fill()
for i in range(5):
    pen.forward(130)
    pen.right(144)
pen.end_fill()

pen.penup()
pen.goto(0,0)
pen.pendown()

petalColor = ["cyan","lime","violet","orange","deeppink"]
for i in range(36):
    pen.color(petalColor[i % len(petalColor)], petalColor[(i + 2) % len(petalColor)])
    pen.begin_fill()
    for j in range(4):
        pen.forward(55)
        pen.right(90)
    pen.end_fill()
    pen.right(10)

turtle.done()