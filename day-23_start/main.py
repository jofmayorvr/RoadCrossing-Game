import turtle as t
import random
import time
import Cars
import Player
import Scoreboard
import Gameover


player = Player.Player()
car = Cars.car()
carspawnrates=0
score = 0

scoreboard = Scoreboard.Scoreboard(player.ycor(),player.level)

screen = t.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.tracer(0)

screen.listen()
screen.onkeypress(player.up, "w")
screen.onkeypress(player.down, "s")
screen.onkeypress(player.leftt, "a")
screen.onkeypress(player.rightt, "d")

while car.gameover==False:
    time.sleep(0.1)
    screen.update()
    player.isFinished()
    scoreboard.clear()
    scoreboard=Scoreboard.Scoreboard(player.ycor(),player.level)
    if player.level <=1:
        carspawnrates+=1
    else:
        carspawnrates+=player.level
    if carspawnrates%5==0:
        car = Cars.car()
    car.moveCars()
    car.isCollision(player.pos())
    if car.gameover==True:
        gameuver=Gameover.Gameover()


screen.exitonclick()
