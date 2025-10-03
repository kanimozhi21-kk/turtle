from turtle import *
import turtle

k=turtle.Screen()
t=turtle.Turtle()
t.reset()
t.penup()
turtle.bgcolor("black")
turtle.title("")

t.hideturtle()
t.pensize(5)
t.speed(10)
t.setposition(4,-230)
t.pendown()
t.begin_fill()
t.color("red")
t.pencolor("white")

t.lt(145)
t.fd(323)
t.circle(-190,200)
t.setheading(55)
#t.left(100)
t.circle(-190,200)
t.forward(323)

t.penup()
t.goto(-170,20)
t.pendown()
t.pencolor("white")
t.write("""
KANIMOZHI""",font=("verdana",40,"bold"))

'''t.lt(140)
t.fd(180)
t.circle(-90,200)
t.setheading(60)
t.circle(-90,200)
t.forward(178)'''
t.end_fill()
done()
