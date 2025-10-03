import turtle as t

class Gameover(t.Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color("black")
        self.hideturtle()
        self.write("Game Over",True,"center",("Courier", 20, "normal"))


