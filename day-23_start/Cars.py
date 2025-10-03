import turtle
import random

COLORS = ['red', 'green', 'blue', 'yellow', 'magenta', 'cyan']
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
RANDOMY=random.randint(-200,200)
STARTING_POINT = 330
CARS=[]

class car(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape('square')
        self.penup()
        self.shapesize(1,2)
        self.setposition(STARTING_POINT,random.randint(-200,200))
        self.color(random.choice(COLORS))
        self.setheading(180)
        self.gameover = False
        CARS.append(self)
        self.car = len(CARS)
    def moveCars(self):
        for car in CARS:
            car.forward(10)

    def isCollision(self,pos):
        for car in CARS:
            if car.distance(pos)<20:
                self.gameover = True
