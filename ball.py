from turtle import Turtle

class Ball(Turtle):
    
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.penup()
        self.speed(1)
        self.x_step = 10
        self.y_step = 10

    def move(self):
        new_x = self.xcor() + self.x_step
        new_y = self.ycor() + self.y_step
        self.goto(new_x, new_y)

    
    def bounce(self):
        self.y_step *= -1

    def x_end(self):
        self.x_step *= -1
        

    def distance(self, paddle):
        if abs(self.xcor()-paddle.xcor()) < 20 and abs(self.ycor()-paddle.ycor()) < 50:
            return 14
        else:
            return 16

    def miss(self):
        self.goto(0, 0)
        self.x_end()