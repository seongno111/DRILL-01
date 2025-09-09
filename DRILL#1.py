import turtle

def movingw():
    turtle.setheading(90)
    turtle.forward(50)
    turtle.stamp()
def movings():
    turtle.setheading(270)
    turtle.forward(50)
    turtle.stamp()
def movinga():
    turtle.setheading(180)
    turtle.forward(50)
    turtle.stamp()
def movingd():
    turtle.setheading(0)
    turtle.forward(50)
    turtle.stamp()
def restart():
    turtle.reset()

turtle.shape('turtle')
turtle.onkey(movingw, 'w')
turtle.onkey(movings, 's')
turtle.onkey(movinga, 'a')
turtle.onkey(movingd, 'd')
turtle.onkey(restart, 'Escape')
turtle.listen()
turtle.mainloop()
