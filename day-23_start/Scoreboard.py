import turtle

FONT = ("Courier", 20, "normal")

class Scoreboard(turtle.Turtle):
    def __init__(self,position,level):
        super().__init__()
        self.penup()
        self.goto(-235,255)
        self.color("black")
        self.shapesize(1,3)
        self.hideturtle()
        self.write(f"Level:{level}",True,align="center",font=FONT)


        if position >=200:
            self.clear()
