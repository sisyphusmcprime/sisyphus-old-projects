# Imports
import random, time, os
from random import randint
#---------------------------------------#
#Booleans for animations
run = True
jump = False
#-FUNCTIONS-----------------------------#
# Animations
# RUN	
def animationRun(runParts):
	run = True
	jump = False
	while run:
		start = [" -", "--"]
		for i in range(len(runParts)):
			starter = start[randint(0, len(start) - 1)]
			part = runParts[i]
		#	print("  ", starter, "--------------", part, flush = True)
		time.sleep(1)
		os.system('clear')
# Jump
# decor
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
		print(xStr + part)
#x=y^2
def getx_eq_y_sq(frameIndex, jumpHtPerFrame, objHt):
	posY = frameIndex * jumpHtPerFrame
	posX = posY ** 2
	return posX,posY

def moveIn_x_eq_y_sq(obj, jumpHtPerFrame, frameHt, frameW): 
    objHt = len(obj)
    noOfFrames = abs(int(frameHt/ jumpHtPerFrame))
    for i in range(noOfFrames):
        posX,posY = getx_eq_y_sq(i,jumpHtPerFrame,objHt)
        #print(posX,posY)
        printObjInFrame(obj, posX, posY, frameHt, frameW)
        time.sleep(1)
        os.system('clear') 

# location
def getPositionForJump(upOrDown, frameIndex, jumpHtPerFrame, objHt):
	if upOrDown == "up":
		posX = 1 #jumping on the same place
		posY = int(frameIndex * jumpHtPerFrame + objHt)
	else:
		posX = 1
		posY = int(frameIndex * jumpHtPerFrame - objHt)
	return posX, posY	

# jump up	
def jumpUp(obj, jumpHtPerFrame, frameHt, frameW):
	objHt = len(obj)
	noOfFrames = abs(int(frameHt/ jumpHtPerFrame))
	for i in range(noOfFrames):
		posX,posY = getPositionForJump("up", i,jumpHtPerFrame,objHt)
		#print(posX,posY)
		printObjInFrame(obj, posX, posY, frameHt, frameW) 	
		time.sleep(1)
		os.system('clear')

# jump down
def jumpDown(obj, jumpHtPerFrame, frameHt, frameW):
	objHt = len(obj)
	noOfFrames = abs(int(frameHt/ jumpHtPerFrame))
	for i in range(noOfFrames,1,-1):
		posX, posY = getPositionForJump("down", i,jumpHtPerFrame,objHt)
		printObjInFrame(obj, posX, posY, frameHt, frameW) 	
		time.sleep(1)
		os.system('clear')

# jump animation
def animationJump(obj, frameHt, frameW, jumpHtPerFrame):
	#jumpUp(obj,jumpHtPerFrame,frameHt, frameW)
	#jumpDown(obj,jumpHtPerFrame, frameHt, frameW)
	moveIn_x_eq_y_sq(obj,jumpHtPerFrame,frameHt, frameW)
def main():
	box = ["-","||","-"]
	frameHt = 15
	frameW  = 20
	jumpHtPerFrame =  2


if __name__ == "__main__":
	main()
