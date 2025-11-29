from turtle import Turtle, Screen
import time


class PongField():
    def __init__(self):
        screen = Screen()
        screen.setup(width= 900, height= 500)
        screen.bgcolor("black")
        screen.tracer(0)

        dashed_line = Turtle()
        dashed_line.hideturtle()
        dashed_line.goto(x=0, y=-250)
        dashed_line.setheading(90)
        dashed_line.pencolor("white")
        dashed_line.pensize(3)
        dashed_line.speed("fastest")
        for _ in range(25):
            dashed_line.forward(10)
            dashed_line.penup()
            dashed_line.forward(10)
            dashed_line.pendown()
        
        screen.tracer(1)
        screen.exitonclick()


