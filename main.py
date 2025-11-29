from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width= 800, height= 600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

dashed_line = Turtle()
dashed_line.hideturtle()
dashed_line.goto(x=0, y=-300)
dashed_line.setheading(90)
dashed_line.pencolor("white")
dashed_line.pensize(3)

for _ in range(30):
    dashed_line.forward(10)
    dashed_line.penup()
    dashed_line.forward(10)
    dashed_line.pendown()



r_paddle = Paddle((380, 0))
l_paddle = Paddle((-380, 0))
scoreboard = Scoreboard()

screen.tracer(1)
screen.listen()
screen.onkeypress(fun= r_paddle.up, key= "Up")
screen.onkeypress(fun= r_paddle.down, key= "Down")
screen.onkeypress(fun= l_paddle.up, key= "w")
screen.onkeypress(fun= l_paddle.down, key= "s")

ball = Ball()


game_is_on = True
while game_is_on:
    
    ball.move()
    #detect collision with walls
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()
    
    #detect collision with paddles
    elif ball.distance(r_paddle) < 15 or ball.distance(l_paddle) < 15:
        ball.x_end()
    
    #detect when paddles miss the ball
    elif ball.xcor() > 380:
        scoreboard.l_point()
        screen.tracer(0)
        ball.miss()
        screen.tracer(1)
        
    elif ball.xcor() < -380:
        scoreboard.r_point()
        screen.tracer(0)
        ball.miss()
        screen.tracer(1)
        

screen.exitonclick()