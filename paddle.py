from turtle import Turtle

# START_POSITIONS = [(-290, 0), (290, 0)]
class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid= 5, stretch_len=0.4)
        self.color("white")
        self.penup()
        self.goto(position)
        self.speed("fastest")
    
    def up(self):
        self.sety(self.ycor()+10)
    def down(self):
        self.sety(self.ycor()-10)