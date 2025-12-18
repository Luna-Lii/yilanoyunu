import random
import turtle
Puan=0
def up():
    ekran.update()

def yon():
    if yilan.distance(yem)<20:
        x=random.randint(-290,290)
        y=random.randint(-290, 290)
        global Puan
        Puan = Puan + 10
        turtle.goto(-290, 260)
        turtle.clear()
        turtle.goto(-290, 260)
        turtle.write("Puan:")
        turtle.goto(-290, 230)
        turtle.write(Puan,font="Arial 20 bold")
        ekran.update()
        yem.up()
        yem.goto(x,y)
        yem.down()
        up()


def yukari():
    yon()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x,y+20)
    yilan.down()
    up()

def sol():
    yon()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x-20,y)
    yilan.down()
    up()

def sag():
    yon()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x+20,y)
    yilan.down()
    up()


def asagı():
    yon()
    y=yilan.ycor()
    x=yilan.xcor()
    yilan.up()
    yilan.goto(x,y-20)
    yilan.down()
    up()

ekran=turtle.Screen()
ekran.bgcolor("black")
ekran.setup(600,600)
ekran.tracer(0)

yilan=turtle.Turtle()
yilan.color("magenta")
yilan.shape("turtle")
yilan.pensize(20)

yem=turtle.Turtle()
yem.color("red")
yem.shape("circle")
yem.pensize(20)
yem.up()
yem.goto(0,200)
yem.down()

ekran.listen()
ekran.onkeypress(yukari,"Up")
ekran.onkeypress(asagı,"Down")
ekran.onkeypress(sol,"Left")
ekran.onkeypress(sag,"Right")
up()

turtle.color("white")
turtle.up()
turtle.goto(-270,270)
turtle.write("Puan")
ekran.update()



turtle.done()


