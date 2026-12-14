from random import randint

from gamelib import *

game = Game(1024, 768, "HoopsUp!")

court = Image("court.jpg", game)
player1 = Image("player1.png", game)
player2 = Image("player2.png", game)
net = Image("net.png", game)
basketball = Image("basketball.png", game)

court.resizeTo(game.width, game.height)
player1.resizeTo(80, 80)
player2.resizeTo(70, 100)
net.resizeTo(150, 140)
basketball.resizeTo(36, 36)

game.setBackground(court)

player1.moveTo(randint(50, 974), randint(50, 718))
player2.moveTo(randint(50, 974), randint(50, 718))
player1.setSpeed(4, 60)
player2.setSpeed(3, 90)
net.moveTo(game.width / 2, 100)

opponent_score = 0
player1_catching = False
player2_catching = False

while not game.over:
    game.processInput()
    game.drawBackground()
    net.draw()
    player1.move(bounce=True)
    player2.move(bounce=True)
    basketball.moveTo(mouse.x, mouse.y)

    if basketball.collidedWith(net):
        net.moveTo(randint(75, game.width - 75), randint(70, game.height - 70))
        game.score += 5
        player1.setSpeed(player1.speed + 2)
        player2.setSpeed(player2.speed + 2)

    player1_caught_ball = basketball.collidedWith(player1)
    if player1_caught_ball and not player1_catching:
        opponent_score += 5
    player1_catching = player1_caught_ball

    player2_caught_ball = basketball.collidedWith(player2)
    if player2_caught_ball and not player2_catching:
        opponent_score += 5
    player2_catching = player2_caught_ball

    game.displayScore()
    game.drawText("Opponent Score: " + str(opponent_score), 5, 35)
    game.update(60)

game.quit()