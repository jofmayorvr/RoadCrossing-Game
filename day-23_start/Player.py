import turtle

STARTING_POSITION = (0, -200)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 200


class Player(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.penup()
        self.goto(STARTING_POSITION)
        self.setheading(90)
        self.level = 0

    def up(self):
        if self.heading() == 90:
            self.forward(MOVE_DISTANCE)
        else:
            self.setheading(90)

    def down(self):
        if self.heading() == 270:
            self.forward(MOVE_DISTANCE)
        else:
            self.setheading(270)

    def leftt(self):
        if self.heading() == 180:
            self.forward(MOVE_DISTANCE)
        else:
            self.setheading(180)

    def rightt(self):
        if self.heading() == 0:
            self.forward(MOVE_DISTANCE)
        else:
            self.setheading(0)

    def isFinished(self):
        if self.ycor() >= FINISH_LINE_Y:
            self.level += 1
            self.goto(STARTING_POSITION)


