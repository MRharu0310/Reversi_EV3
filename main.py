#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor, InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile, Font
import copy

ev3 = EV3Brick()

whiteImage = [
  [6,2], [7,2], [8,2], [9,2], 
  [4,3], [5,3], [10,3], [11,3], 
  [3,4], [12,4], 
  [3,5], [12,5], 
  [2,6], [13,6], 
  [2,7], [13,7], 
  [2,8], [13,8], 
  [2,9], [13,9], 
  [3,10], [12,10], 
  [3,11], [12,11],
  [4,12], [5,12], [10,12], [11,12], 
  [6,13], [7,13], [8,13], [9,13], 
  ]

blackImage = [
  [6,9,2], 
  [4,11,3], 
  [3,12,4], 
  [3,12,5], 
  [2,13,6], 
  [2,13,7], 
  [2,13,8], 
  [2,13,9], 
  [3,12,10], 
  [3,12,11], 
  [4,11,12], 
  [6,9,13], 
]

rightArrowImage = [
  [8,2,12,6],
  [7,2,11,6],
  [7,3,10,6],
  [2,7,13,7],
  [2,8,13,8],
  [8,13,12,9],
  [7,13,11,9],
  [7,12,10,9],
]

leftArrowImage = [
  [7,2,3,6],
  [8,2,4,6],
  [8,3,5,6],
  [2,7,13,7],
  [2,8,13,8],
  [7,13,3,9],
  [8,13,4,9],
  [8,12,5,9],
]

piecePosition = [
  [0,0,0,0,0,0,0,0], 
  [0,0,0,0,0,0,0,0], 
  [0,0,0,0,0,0,0,0], 
  [0,0,0,2,1,0,0,0], 
  [0,0,0,1,2,0,0,0], 
  [0,0,0,0,0,0,0,0], 
  [0,0,0,0,0,0,0,0], 
  [0,0,0,0,0,0,0,0],
  1
  ]

evaluationInfo = [
    [100, -25, 10, 5, 5, 10, -25, 100],
    [-25, -25, 1, 1, 1, 1, -25, -25],
    [10, 1, 5, 2, 2, 5, 1, 10],
    [5, 1, 2, 1, 1, 2, 1, 5],
    [5, 1, 2, 1, 1, 2, 1, 5],
    [10, 1, 5, 2, 2, 5, 1, 10],
    [-25, -25, 1, 1, 1, 1, -25, -25],
    [100, -25, 10, 5, 5, 10, -25, 100]
]

checkAction = [[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1],[0,1],[1,1]]

saveData = []
saveData.append(copy.deepcopy(piecePosition))
version = 0

pointerPositionX = 0
pointerPositionY = 0

turn = 1
result = 0

def createBlank(x, y):
  ev3.screen.draw_box(x*15+4, y*15+4, (x+1)*15+4, (y+1)*15+4, fill=False, color=Color.BLACK)
  ev3.screen.draw_box(x*15+5, y*15+5, (x+1)*15+3, (y+1)*15+3, fill=True, color=Color.WHITE)


def createBlack(x, y):
  ev3.screen.draw_box(x*15+4, y*15+4, (x+1)*15+4, (y+1)*15+4, fill=False, color=Color.BLACK)
  ev3.screen.draw_box(x*15+5, y*15+5, (x+1)*15+3, (y+1)*15+3, fill=True, color=Color.WHITE)
  for k in range(len(blackImage)):
    ev3.screen.draw_line(x*15+4 + blackImage[k][0], y*15+4 + blackImage[k][2], x*15+4 + blackImage[k][1], y*15+4 + blackImage[k][2])


def createWhite(x, y):
  ev3.screen.draw_box(x*15+4, y*15+4, (x+1)*15+4, (y+1)*15+4, fill=False, color=Color.BLACK)
  ev3.screen.draw_box(x*15+5, y*15+5, (x+1)*15+3, (y+1)*15+3, fill=True, color=Color.WHITE)
  for k in range(len(whiteImage)):
    ev3.screen.draw_pixel(x*15+4 + whiteImage[k][0], y*15+4 + whiteImage[k][1], color=Color.BLACK)


def clearMessage():
  ev3.screen.draw_box(130, 40, 177, 95, fill=True, color=Color.WHITE)


def createMessage(message1, message2, message3, message4):
  clearMessage()
  ev3.screen.set_font(Font(family=None, size=8, bold=False, monospace=False, lang=None, script=None))
  ev3.screen.draw_text(130, 40, message1, text_color=Color.BLACK, background_color=None)
  ev3.screen.draw_text(130, 53, message2, text_color=Color.BLACK, background_color=None)
  ev3.screen.draw_text(130, 66, message3, text_color=Color.BLACK, background_color=None)
  ev3.screen.draw_text(130, 79, message4, text_color=Color.BLACK, background_color=None)


def checkScore():
  blackScore = 0
  whiteScore = 0
  for i in range(8):
    for j in range(8):
      if piecePosition[i][j] == 1:
        blackScore += 1
      if piecePosition[i][j] == 2:
        whiteScore += 1
  ev3.screen.draw_box(130, 0, 177, 40, fill=True, color=Color.WHITE)
  ev3.screen.set_font(Font(family=None, size=12, bold=True, monospace=False, lang=None, script=None))
  ev3.screen.draw_text(155, 5, blackScore, text_color=Color.BLACK, background_color=None)
  ev3.screen.draw_text(155, 20, whiteScore, text_color=Color.BLACK, background_color=None)
  for k in range(len(blackImage)):
    ev3.screen.draw_line(135 + blackImage[k][0], 4 + blackImage[k][2], 135 + blackImage[k][1], 4 + blackImage[k][2])
  for k in range(len(whiteImage)):
    ev3.screen.draw_pixel(135 + whiteImage[k][0], 19 + whiteImage[k][1], color=Color.BLACK)
  if turn == 1:
    ev3.screen.draw_box(130, 4, 175, 19, r=3, fill=False, color=Color.BLACK)
  elif turn == 2:
    ev3.screen.draw_box(130, 19, 175, 34, r=3, fill=False, color=Color.BLACK)
  
  return blackScore, whiteScore


def drawPointer(action):

  global pointerPositionX, pointerPositionY
  
  if action == "UP":
    while Button.UP in ev3.buttons.pressed():
      wait(10)
    x = pointerPositionX * 15 + 4
    y = pointerPositionY * 15 + 4
    ev3.screen.draw_box(x+1, y+1, x+14, y+14, fill=False, color=Color.WHITE)
    if pointerPositionX > 7:
      pointerPositionX = 7
      pointerPositionY = 6
      desplayVersion()
    else:
      pointerPositionY = (pointerPositionY - 1) % 8
    clearMessage()
  
  elif action == "DOWN":
    while Button.DOWN in ev3.buttons.pressed():
      wait(10)
    x = pointerPositionX * 15 + 4
    y = pointerPositionY * 15 + 4
    ev3.screen.draw_box(x+1, y+1, x+14, y+14, fill=False, color=Color.WHITE)
    if pointerPositionX > 7:
      pointerPositionX = 7
      pointerPositionY = 0
      desplayVersion()
    else:
      pointerPositionY = (pointerPositionY + 1) % 8
    clearMessage()
  
  elif action == "LEFT":
    while Button.LEFT in ev3.buttons.pressed():
      wait(10)
    x = pointerPositionX * 15 + 4
    y = pointerPositionY * 15 + 4
    ev3.screen.draw_box(x+1, y+1, x+14, y+14, fill=False, color=Color.WHITE)
    if pointerPositionY == 7:
      if pointerPositionX > 7 or pointerPositionX == 0:
        pointerPositionX = (pointerPositionX - 1) % 10
        desplayVersion()
      else:
        pointerPositionX = (pointerPositionX - 1) % 10
    else:
      pointerPositionX = (pointerPositionX - 1) % 8
    clearMessage()
  
  elif action == "RIGHT":
    while Button.RIGHT in ev3.buttons.pressed():
      wait(10)
    x = pointerPositionX * 15 + 4
    y = pointerPositionY * 15 + 4
    ev3.screen.draw_box(x+1, y+1, x+14, y+14, fill=False, color=Color.WHITE)
    if pointerPositionY == 7:
      if pointerPositionX >= 7:
        pointerPositionX = (pointerPositionX + 1) % 10
        desplayVersion()
      else:
        pointerPositionX = (pointerPositionX + 1) % 10

    else:
      pointerPositionX = (pointerPositionX + 1) % 8
    clearMessage()

  if pointerPositionX <= 7:
    x = pointerPositionX * 15 + 4
    y = pointerPositionY * 15 + 4
    ev3.screen.draw_box(x+1, y+1, x+14, y+14, fill=False, color=Color.BLACK)


def desplayVersion():
  ev3.screen.draw_box(130, 95, 177, 124, fill=True, color=Color.WHITE)
  ev3.screen.set_font(Font(family=None, size=10, bold=False, monospace=False, lang=None, script=None))
  ev3.screen.draw_text(130, 95, "Move: " + str(version + 1) , text_color=Color.BLACK, background_color=None)

  if pointerPositionX <= 7:
    ev3.screen.draw_box(135, 109, 150, 124, r=3, fill=False, color=Color.BLACK)
    ev3.screen.draw_box(155, 109, 170, 124, r=3, fill=False, color=Color.BLACK)
    for i in range(len(leftArrowImage)):
      ev3.screen.draw_line(135 + leftArrowImage[i][0], 109 + leftArrowImage[i][1], 135 + leftArrowImage[i][2], 109 + leftArrowImage[i][3])
    for i in range(len(rightArrowImage)):
      ev3.screen.draw_line(155 + rightArrowImage[i][0], 109 + rightArrowImage[i][1], 155 + rightArrowImage[i][2], 109 + rightArrowImage[i][3])
  
  elif pointerPositionX == 8:
    ev3.screen.draw_box(135, 109, 150, 124, r=3, fill=True, color=Color.BLACK)
    ev3.screen.draw_box(155, 109, 170, 124, r=3, fill=False, color=Color.BLACK)
    for i in range(len(leftArrowImage)):
      ev3.screen.draw_line(135 + leftArrowImage[i][0], 109 + leftArrowImage[i][1], 135 + leftArrowImage[i][2], 109 + leftArrowImage[i][3], color=Color.WHITE)
    for i in range(len(rightArrowImage)):
      ev3.screen.draw_line(155 + rightArrowImage[i][0], 109 + rightArrowImage[i][1], 155 + rightArrowImage[i][2], 109 + rightArrowImage[i][3])

  elif pointerPositionX == 9:
    ev3.screen.draw_box(135, 109, 150, 124, r=3, fill=False, color=Color.BLACK)
    ev3.screen.draw_box(155, 109, 170, 124, r=3, fill=True, color=Color.BLACK)
    for i in range(len(leftArrowImage)):
      ev3.screen.draw_line(135 + leftArrowImage[i][0], 109 + leftArrowImage[i][1], 135 + leftArrowImage[i][2], 109 + leftArrowImage[i][3])
    for i in range(len(rightArrowImage)):
      ev3.screen.draw_line(155 + rightArrowImage[i][0], 109 + rightArrowImage[i][1], 155 + rightArrowImage[i][2], 109 + rightArrowImage[i][3], color=Color.WHITE)


def checkAndFlip(checkX, checkY):

  global turn, result, version
  if turn == 1:
    targetColor = 2
  if turn == 2:
    targetColor = 1
  reverseTotal = 0
  baseSound = 0

  if piecePosition[checkY][checkX] != 0:
    createMessage("You can't","put here.","","")
    ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
    return 0

  for i in range(len(checkAction)):
    status = "not sure"
    x = checkX
    y = checkY
    reverseTimes = 0

    x += checkAction[i][0]
    y += checkAction[i][1]

    while (x >= 0 and x <= 7) and (y >= 0 and y <= 7):
      if piecePosition[y][x] == targetColor:
        reverseTimes += 1
        x += checkAction[i][0]
        y += checkAction[i][1]
      elif piecePosition[y][x] == turn:
        status = "ok"
        break
      elif piecePosition[y][x] == 0:
        break
    
    if status == "ok" and reverseTimes != 0:
      x = checkX
      y = checkY
      reverseTotal += reverseTimes
      for j in range(reverseTimes + 1):
        if turn == 1:
          piecePosition[y][x] = 1
          createBlack(x, y)
        elif turn == 2:
          piecePosition[y][x] = 2
          createWhite(x, y)
        if (x != checkX or y != checkY) or baseSound == 0:
          ev3.speaker.play_file(SoundFile.CLICK)
          baseSound = 1
        x += checkAction[i][0]
        y += checkAction[i][1]

  if reverseTotal != 0:
    if turn == 1:
      turn = 2
      checkScore()
      if checkSkip():
        if checkSkip():
          createMessage("Both can't","make a move.","Game over.","")
          ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
          wait(1000)
          blackScore, whiteScore = checkScore()
          if blackScore > whiteScore:
            createMessage("Black win!","","","")
            ev3.speaker.play_file(SoundFile.CONFIRM)
            result = 1
          elif blackScore < whiteScore:
            createMessage("White win!","","","")
            ev3.speaker.play_file(SoundFile.CONFIRM)
            result = 2
          else:
            createMessage("Draw!","","","")
            ev3.speaker.play_file(SoundFile.CONFIRM)
            result = 3

    elif turn == 2:
      turn = 1
      checkScore()
      if checkSkip():
        if checkSkip():
          createMessage("Both can't","make a move.","Game over.","")
          ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
          wait(1000)
          blackScore, whiteScore = checkScore()
          if blackScore > whiteScore:
            createMessage("Black win!","","","")
            ev3.speaker.play_file(SoundFile.CONFIRM)
            result = 1
          elif blackScore < whiteScore:
            createMessage("White win!","","","")
            ev3.speaker.play_file(SoundFile.CONFIRM)
            result = 2
          else:
            createMessage("Draw!","","","")
            ev3.speaker.play_file(SoundFile.CONFIRM)
            result = 3

    piecePosition[8] = turn
    if len(saveData) > version + 1 :
      del saveData[version + 1:]
    saveData.append(copy.deepcopy(piecePosition))
    version += 1
    desplayVersion()
  else:
    createMessage("You can't","put here.","","")
    drawPointer("NONE")
    ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
    return 0

  drawPointer("NONE")
  return reverseTotal


def drawBoard():
  for i in range(8):
    for j in range(8):
      if piecePosition[i][j] == 0:
        createBlank(j, i)
      if piecePosition[i][j] == 1:
        createBlack(j, i)
      if piecePosition[i][j] == 2:
        createWhite(j, i)


def canPut(checkX, checkY):

  global turn
  if turn == 1:
    targetColor = 2
  if turn == 2:
    targetColor = 1

  if piecePosition[checkY][checkX] != 0:
    return 0

  for i in range(len(checkAction)):
    x = checkX
    y = checkY
    reverseTimes = 0

    x += checkAction[i][0]
    y += checkAction[i][1]

    while (x >= 0 and x <= 7) and (y >= 0 and y <= 7):
      if piecePosition[y][x] == targetColor:
        reverseTimes += 1
        x += checkAction[i][0]
        y += checkAction[i][1]
      elif piecePosition[y][x] == turn:
        if reverseTimes > 0:
          return reverseTimes
        break
      elif piecePosition[y][x] == 0:
        break
  return 0


def checkSkip():
  global turn
  for i in range(8):
    for j in range(8):
      if canPut(j, i) > 0:
        return False
  if turn == 1:
    createMessage("Black can't","make a move.","Passing","turn...")
    ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
    wait(1000)
    turn = 2
    checkScore()

  elif turn == 2:
    createMessage("White can't","make a move.","Passing","turn...")
    ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
    wait(1000)
    turn = 1
    checkScore()
  return True


def simulateScore(boardList, checkX, checkY, checkTurn):
  simulateBoard = copy.deepcopy(boardList)

  if checkTurn == 1:
    targetColor = 2
  if checkTurn == 2:
    targetColor = 1
  reverseTotal = 0

  if simulateBoard[checkY][checkX] != 0:
    return -100000, "not available"

  for i in range(len(checkAction)):
    status = "not sure"
    x = checkX
    y = checkY
    reverseTimes = 0

    x += checkAction[i][0]
    y += checkAction[i][1]

    while (x >= 0 and x <= 7) and (y >= 0 and y <= 7):
      if simulateBoard[y][x] == targetColor:
        reverseTimes += 1
        x += checkAction[i][0]
        y += checkAction[i][1]
      elif simulateBoard[y][x] == checkTurn:
        status = "ok"
        break
      elif simulateBoard[y][x] == 0:
        break
    
    if status == "ok" and reverseTimes != 0:
      x = checkX
      y = checkY
      reverseTotal += reverseTimes
      for j in range(reverseTimes + 1):
        if checkTurn == 1:
          simulateBoard[y][x] = 1
        elif checkTurn == 2:
          simulateBoard[y][x] = 2
        x += checkAction[i][0]
        y += checkAction[i][1]
  
  if reverseTotal != 0:
    blackBoardScore = 0
    whiteBoardScore = 0
    for i in range(8):
      for j in range(8):
        if simulateBoard[j][i] == 1:
          blackBoardScore += evaluationInfo[j][i]
        elif simulateBoard[j][i] == 2:
          whiteBoardScore += evaluationInfo[j][i]
    if checkTurn == 1:
      return blackBoardScore - whiteBoardScore, copy.deepcopy(simulateBoard)
    elif checkTurn == 2:
      return whiteBoardScore - blackBoardScore, copy.deepcopy(simulateBoard)
  else:
    return -100000, "not available"


def evaluateBoard():
  evaluateResult = [[],[],[],[],[],[],[],[]]
  oppTotalWorstScore = 100000
  bestLocation = None
  for i in range(8):
    for j in range(8):
      firstScore, secondSimulateBoard = simulateScore(piecePosition, j, i, 2)
      if secondSimulateBoard != "not available":
        oppBestScore = -100000
        for k in range(8):
          for l in range(8):
            score, info = simulateScore(secondSimulateBoard, l, k, 1)
            if score > oppBestScore:
              oppBestScore = score
        evaluateResult[i].append(oppBestScore)
        if oppBestScore < oppTotalWorstScore:
          oppTotalWorstScore = oppBestScore
          bestLocation = [j, i]
      else:
        evaluateResult[i].append("#")
  for i in range(8):
    print(evaluateResult[i])
  print("-------------------------")
  return bestLocation[0], bestLocation[1]

def cpuTurn():
  createMessage("Computer","Thinking...","","")
  targetX, targetY = evaluateBoard()
  clearMessage()
  while targetX != pointerPositionX or targetY != pointerPositionY:
    if targetX < pointerPositionX:
      drawPointer("LEFT")
    elif targetX > pointerPositionX:
      drawPointer("RIGHT")
    elif targetY < pointerPositionY:
      drawPointer("UP")
    elif targetY > pointerPositionY:
      drawPointer("DOWN")
    wait(300)
  checkAndFlip(pointerPositionX, pointerPositionY)



ev3.screen.clear()
selectMode = "cpu"
selectStatus = 0
ev3.screen.draw_box(20, 34, 159, 60, r=3, fill=True, color=Color.BLACK)
ev3.screen.draw_box(20, 67, 159, 93, r=3, fill=False, color=Color.BLACK)
ev3.screen.set_font(Font(family=None, size=12, bold=True, monospace=False, lang=None, script=None))
ev3.screen.draw_text(38, 41, "Play vs Computer" , text_color=Color.WHITE, background_color=None)
ev3.screen.draw_text(45, 74, "Play vs Player" , text_color=Color.BLACK, background_color=None)

while selectStatus == 0:
  pressed = ev3.buttons.pressed()
  if Button.UP in pressed or Button.DOWN in pressed:
    ev3.speaker.play_file(SoundFile.CLICK)
    while Button.UP in ev3.buttons.pressed() or Button.DOWN in ev3.buttons.pressed():
      wait(10)
    if selectMode == "cpu":
      selectMode = "player"
      ev3.screen.clear()
      ev3.screen.draw_box(20, 34, 159, 60, r=3, fill=False, color=Color.BLACK)
      ev3.screen.draw_box(20, 67, 159, 93, r=3, fill=True, color=Color.BLACK)
      ev3.screen.set_font(Font(family=None, size=12, bold=True, monospace=False, lang=None, script=None))
      ev3.screen.draw_text(38, 41, "Play vs Computer" , text_color=Color.BLACK, background_color=None)
      ev3.screen.draw_text(45, 74, "Play vs Player" , text_color=Color.WHITE, background_color=None)
    elif selectMode == "player":
      selectMode = "cpu"
      ev3.screen.clear()
      ev3.screen.draw_box(20, 34, 159, 60, r=3, fill=True, color=Color.BLACK)
      ev3.screen.draw_box(20, 67, 159, 93, r=3, fill=False, color=Color.BLACK)
      ev3.screen.set_font(Font(family=None, size=12, bold=True, monospace=False, lang=None, script=None))
      ev3.screen.draw_text(38, 41, "Play vs Computer" , text_color=Color.WHITE, background_color=None)
      ev3.screen.draw_text(45, 74, "Play vs Player" , text_color=Color.BLACK, background_color=None)
  if Button.CENTER in pressed:
    ev3.speaker.play_file(SoundFile.CLICK)
    while Button.CENTER in ev3.buttons.pressed():
      wait(10)
    ev3.screen.clear()
    selectStatus = 1

drawBoard()
checkScore()
drawPointer("NONE")
desplayVersion()

while selectStatus == 1:
  pressed = ev3.buttons.pressed()
  if Button.UP in pressed:
    drawPointer("UP")
  if Button.DOWN in pressed:
    drawPointer("DOWN")
  if Button.LEFT in pressed:
    drawPointer("LEFT")
  if Button.RIGHT in pressed:
    drawPointer("RIGHT")
  if Button.CENTER in pressed:
    while Button.CENTER in ev3.buttons.pressed():
      wait(10)
    if pointerPositionX <= 7 and ((selectMode == "cpu" and turn == 1) or selectMode == "player"):
      checkAndFlip(pointerPositionX, pointerPositionY)
      while selectMode == "cpu" and turn == 2:
        cpuTurn()
    elif pointerPositionX <= 7 and (selectMode == "cpu" and turn == 2):
      createMessage("You can't","change the","computer's","turn.")
      ev3.speaker.play_file(SoundFile.GENERAL_ALERT)
    elif pointerPositionX == 8:
      ev3.speaker.play_file(SoundFile.CLICK)
      if version > 0:
        version -= 1
        piecePosition = copy.deepcopy(saveData[version])
        turn = piecePosition[8]
        drawBoard()
        drawPointer("NONE")
        checkScore()
        desplayVersion()
    elif pointerPositionX == 9:
      ev3.speaker.play_file(SoundFile.CLICK)
      if version < len(saveData) - 1:
        version += 1
        piecePosition = copy.deepcopy(saveData[version])
        turn = piecePosition[8]
        drawBoard()
        drawPointer("NONE")
        checkScore()
        desplayVersion()