# Imports
import random, time, os
from random import randint
#-ANIMATIONS----------------#
def printObjInFrame(obj, posX, posY, frameHt, frameW):
	# This uses X/Y coords for easier understanding; it doesn't really calculate on a grid
	printX = int(posX)
	printY = int(frameHt - posY)
	xStr = ""
	for x in range(printX):
		xStr = xStr + " "
	for y in range(printY):
		print(xStr + "\n")
	for i in range(len(obj)):
		part = obj[i]
		print(xStr + part, flush = True)
	time.sleep(1)
	os.system('clear')
#-RUN-----------------------#	
def animationRun(obj, frameHt, frameW):
	noX = randint(2, 8)
	x = ""
	for sp in range(noX):
		x += " "
	printObjInFrame(obj, x, frameHt - 1, frameHt, frameW)
#--------------------------#
#-JUMP---------------------#
def getPositionForJump(upOrDown, frameIndex, jumpHtPerFrame, objHt):
	if upOrDown == "up":
		posX = 1
		posY = int(frameIndex * jumpHtPerFrame + objHt)
	else:
		posX = 1
		posY = int(frameIndex * jumpHtPerFrame - objHt)
	return posX, posY	
#----#
def jumpUp(obj, jumpHtPerFrame, frameHt, frameW):
	objHt = len(obj)
	noOfFrames = abs(int(frameHt / jumpHtPerFrame))
	for i in range(noOfFrames):
		posX, posY = getPositionForJump("up", i, jumpHtPerFrame, objHt)
		printObjInFrame(obj, posX, posY, frameHt, frameW) 	
#----#
def jumpDown(obj, jumpHtPerFrame, frameHt, frameW):
	objHt = len(obj)
	noOfFrames = abs(int(frameHt / jumpHtPerFrame))
	for i in range(noOfFrames, 1, -1):
		posX, posY = getPositionForJump("down", i, jumpHtPerFrame, objHt)
		printObjInFrame(obj, posX, posY, frameHt, frameW) 	
#------#
def animationJump(obj, frameHt, frameW, jumpHtPerFrame):
	jumpUp(obj,jumpHtPerFrame,frameHt, frameW)
	jumpDown(obj,jumpHtPerFrame, frameHt, frameW)
#------------------------------#
#-ENEMIES----------------------#
def animationEnemies(x, inc, frameHt, frameW):
	enemyCactus = [" _ ", "|.|", "|.|", "|.|"]
	#---#
	enemyDemon = "| |", " 0 ", "./|\.", "./ \.", "| |"] 
	#---#
	allEnemies = [enemyCactus, enemyDemon]
	#---#
	enemyI = randint(0, len(allEnemies) - 1)
	EL = allEnemies[enemyI]
	#-#	
	x = frameW - inc
	printObjInFrame(EL, x, frameHt - 1, frameHt, frameW)
	return x
#-COINS-----------------------#
def coinSpawn(x, inc, frameHt, frameW)
	coin = [" _ ", "./ \.", "|||", "\_/"]
	#---#
	randY = randint(frameHt/2, frameHt - 1)
	x = frameW - inc
	printObjInFrame(coin, x, randY, frameHt, frameW)
	return x
#------------------------------#
